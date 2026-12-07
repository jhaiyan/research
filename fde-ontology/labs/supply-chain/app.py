import json
import os
from datetime import datetime, timedelta, timezone
from typing import Annotated
from urllib.error import URLError
from urllib.request import Request, urlopen
from uuid import UUID, uuid4

import psycopg
from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb
from pydantic import AwareDatetime, BaseModel, Field

app = FastAPI(title="供应链订单例外处理")
bearer = HTTPBearer()
identities = {
    "north-reader": ("north", "reader"),
    "north-planner": ("north", "planner"),
    "north-approver": ("north", "approver"),
    "north-operator": ("north", "operator"),
    "south-planner": ("south", "planner"),
    "south-approver": ("south", "approver"),
}


def identity(credentials: Annotated[HTTPAuthorizationCredentials, Depends(bearer)]):
    actor = credentials.credentials
    if actor not in identities:
        raise HTTPException(401, "unknown test identity")
    tenant, role = identities[actor]
    return tenant, role, actor


Identity = Annotated[tuple[str, str, str], Depends(identity)]


def database():
    return psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row)


def require(user, role):
    if user[1] != role:
        raise HTTPException(403, f"{role} role required")


def audit(db, user, event, target, details=None):
    db.execute(
        """INSERT INTO operation_audit (tenant, actor, event, target, details)
           VALUES (%s, %s, %s, %s, %s)""",
        (user[0], user[2], event, str(target), Jsonb(details or {})),
    )


def order(db, tenant, order_id, lock=False):
    locking_clause = " FOR SHARE OF o, i" if lock else ""
    record = db.execute(
        """SELECT o.id, o.sku, o.warehouse, o.needed, o.promised_at,
                  o.version AS order_version, i.available, i.observed_at,
                  i.version AS inventory_version
           FROM order_line o JOIN inventory i USING (tenant, sku, warehouse)
           WHERE o.tenant = %s AND o.id = %s""" + locking_clause,
        (tenant, order_id),
    ).fetchone()
    if record is None:
        raise HTTPException(404, "order or inventory unavailable")
    return record


def snapshot(record):
    observed = record["observed_at"]
    age = datetime.now(timezone.utc) - observed
    shortage = max(0, record["needed"] - record["available"])
    return {
        "order_id": record["id"],
        "sku": record["sku"],
        "warehouse": record["warehouse"],
        "promised_at": record["promised_at"].isoformat(),
        "needed": record["needed"],
        "available": record["available"],
        "observed_at": observed.isoformat(),
        "order_version": record["order_version"],
        "inventory_version": record["inventory_version"],
        "fresh": timedelta(0) <= age <= timedelta(hours=24),
        "shortage": shortage,
    }


def proposal(db, tenant, proposal_id, lock=False):
    locking_clause = " FOR UPDATE" if lock else ""
    row = db.execute(
        "SELECT * FROM proposal WHERE tenant = %s AND id = %s" + locking_clause,
        (tenant, proposal_id),
    ).fetchone()
    if row is None:
        raise HTTPException(404, "proposal unavailable")
    return row


def eligibility(db, row):
    current = snapshot(order(db, row["tenant"], row["order_id"], lock=True))
    if not current["fresh"]:
        return "inventory_stale"
    if (
        row["inventory_version"] != current["inventory_version"]
        or row["order_version"] != current["order_version"]
        or row["quantity"] != current["shortage"]
    ):
        return "snapshot_changed"
    if row["expires_at"] and row["expires_at"] <= datetime.now(timezone.utc):
        return "approval_expired"
    return None


def stale(db, user, row, reason):
    db.execute("UPDATE proposal SET status = 'stale' WHERE id = %s", (row["id"],))
    audit(db, user, "proposal_invalidated", row["id"], {"reason": reason})
    return JSONResponse({"status": "stale", "reason": reason}, status_code=409)


def reconcile(db, user, row, receipt):
    db.execute(
        "UPDATE proposal SET status = 'committed', receipt = %s WHERE id = %s",
        (receipt, row["id"]),
    )
    audit(db, user, "erp_receipt_confirmed", row["id"], {"receipt": receipt})
    return {"status": "committed", "receipt": receipt}


def read_erp(erp, row):
    found = erp.execute(
        "SELECT tenant, order_id, quantity, receipt FROM mock_erp.receipt WHERE operation_id = %s",
        (row["id"],),
    ).fetchone()
    if found is None:
        return None
    if any(found[key] != row[key] for key in ("tenant", "order_id", "quantity")):
        raise HTTPException(409, "ERP receipt conflicts with operation parameters")
    return found["receipt"]


def write_erp(erp, row):
    receipt = f"ERP-{row['id']}"
    erp.execute(
        """INSERT INTO mock_erp.receipt (operation_id, tenant, order_id, quantity, receipt)
           VALUES (%s, %s, %s, %s, %s)""",
        (row["id"], row["tenant"], row["order_id"], row["quantity"], receipt),
    )
    return receipt


def recommend(evidence):
    if not evidence["fresh"]:
        return "escalate", "inventory_stale", "rules"
    if not evidence["shortage"]:
        return "observe", "no_shortage", "rules"
    base = os.getenv("MODEL_API_BASE")
    model = os.getenv("MODEL_NAME")
    if not base and not model:
        return "draft", "shortage_confirmed", "rules"
    if not base or not model:
        return "escalate", "model_configuration_incomplete", "model"
    question = {
        "model": model,
        "messages": [
            {"role": "system", "content": "Classify the synthetic stock shortage. Reply with exactly draft or escalate."},
            {"role": "user", "content": json.dumps(evidence)},
        ],
    }
    headers = {"Content-Type": "application/json"}
    if key := os.getenv("MODEL_API_KEY"):
        headers["Authorization"] = f"Bearer {key}"
    request = Request(
        f"{base.rstrip('/')}/chat/completions", json.dumps(question).encode(), headers
    )
    try:
        with urlopen(request, timeout=8) as response:
            reply = json.loads(response.read(262144))["choices"][0]["message"]["content"]
            decision = reply.strip().lower()
            if decision in {"draft", "escalate"}:
                return decision, f"model_{decision}", model
    except (URLError, TimeoutError, ValueError, KeyError, IndexError, TypeError, AttributeError):
        pass
    return "escalate", "model_unavailable_or_invalid", model


class Draft(BaseModel):
    order_version: int = Field(gt=0)
    inventory_version: int = Field(gt=0)


class InventoryEvent(BaseModel):
    event_id: str = Field(min_length=1, max_length=100)
    sku: str = Field(min_length=1, max_length=100)
    warehouse: str = Field(min_length=1, max_length=100)
    available: int = Field(ge=0)
    observed_at: AwareDatetime


class WritePolicy(BaseModel):
    enabled: bool


@app.get("/health")
def health():
    with database() as db:
        db.execute("SELECT 1 FROM write_policy").fetchone()
    return {"status": "ok"}


@app.get("/orders/{order_id}")
def read_order(order_id: str, user: Identity):
    with database() as db:
        return snapshot(order(db, user[0], order_id))


@app.get("/orders/{order_id}/recommendation")
def recommendation(order_id: str, user: Identity):
    with database() as db:
        evidence = snapshot(order(db, user[0], order_id))
    decision, reason, source = recommend(evidence)
    return {"decision": decision, "reason": reason, "source": source, "evidence": evidence}


@app.get("/orders/{order_id}/inventory-as-of")
def inventory_as_of(order_id: str, valid_at: AwareDatetime, known_at: AwareDatetime, user: Identity):
    with database() as db:
        current_order = order(db, user[0], order_id)
        event = db.execute(
            """SELECT event_id, available, observed_at, recorded_at
               FROM inventory_event
               WHERE tenant = %s AND sku = %s AND warehouse = %s
                 AND observed_at <= %s AND recorded_at <= %s
               ORDER BY observed_at DESC LIMIT 1""",
            (user[0], current_order["sku"], current_order["warehouse"], valid_at, known_at),
        ).fetchone()
    return {"order_id": order_id, "valid_at": valid_at, "known_at": known_at, "observation": event}


@app.post("/orders/{order_id}/proposals", status_code=201)
def draft(order_id: str, body: Draft, user: Identity):
    require(user, "planner")
    with database() as db:
        evidence = snapshot(order(db, user[0], order_id, lock=True))
        if (
            body.order_version != evidence["order_version"]
            or body.inventory_version != evidence["inventory_version"]
            or not evidence["fresh"]
            or not evidence["shortage"]
        ):
            raise HTTPException(409, "fresh shortage snapshot required")
        proposal_id = uuid4()
        created = db.execute(
            """INSERT INTO proposal
               (id, tenant, order_id, order_version, inventory_version, quantity, evidence, created_by)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
               ON CONFLICT (tenant, order_id, order_version, inventory_version)
               WHERE status <> 'stale' DO NOTHING
               RETURNING id""",
            (
                proposal_id, user[0], order_id, evidence["order_version"],
                evidence["inventory_version"], evidence["shortage"], Jsonb(evidence), user[2],
            ),
        ).fetchone()
        if created is None:
            previous = db.execute(
                """SELECT id, status, quantity FROM proposal
                   WHERE tenant = %s AND order_id = %s AND order_version = %s
                     AND inventory_version = %s AND status <> 'stale'""",
                (user[0], order_id, evidence["order_version"], evidence["inventory_version"]),
            ).fetchone()
            if previous is None:
                raise HTTPException(409, "existing draft changed; retry with a fresh snapshot")
            return JSONResponse({**previous, "id": str(previous["id"])}, status_code=200)
        audit(db, user, "proposal_created", proposal_id, evidence)
    return {"id": proposal_id, "status": "draft", "quantity": evidence["shortage"]}


@app.post("/proposals/{proposal_id}/approve")
def approve(proposal_id: UUID, user: Identity):
    require(user, "approver")
    try:
        with database() as db:
            row = proposal(db, user[0], proposal_id, lock=True)
            if row["status"] != "draft" or row["created_by"] == user[2]:
                raise HTTPException(409, "independent approval of draft required")
            if reason := eligibility(db, row):
                return stale(db, user, row, reason)
            expires_at = datetime.now(timezone.utc) + timedelta(minutes=15)
            db.execute(
                "UPDATE proposal SET status = 'approved', approved_by = %s, expires_at = %s WHERE id = %s",
                (user[2], expires_at, proposal_id),
            )
            audit(db, user, "proposal_approved", proposal_id, {"expires_at": expires_at.isoformat()})
            return {"status": "approved", "expires_at": expires_at}
    except psycopg.errors.UniqueViolation:
        raise HTTPException(409, "order already has an active approval or receipt") from None


@app.post("/proposals/{proposal_id}/execute")
def execute(proposal_id: UUID, user: Identity, lose_receipt: bool = False, pause_before_dispatch: bool = False):
    require(user, "approver")
    with database() as db:
        row = proposal(db, user[0], proposal_id, lock=True)
        if row["status"] == "committed":
            return {"status": "committed", "receipt": row["receipt"]}
        if row["status"] not in ("approved", "pending"):
            raise HTTPException(409, "approval required")
        if row["status"] == "approved":
            if reason := eligibility(db, row):
                return stale(db, user, row, reason)
            db.execute("UPDATE proposal SET status = 'pending' WHERE id = %s", (proposal_id,))
            audit(db, user, "execution_intent_recorded", proposal_id, {"quantity": row["quantity"]})
            if pause_before_dispatch:
                return JSONResponse({"status": "pending", "reason": "dispatch_deferred"}, 202)

    with database() as db:
        row = proposal(db, user[0], proposal_id, lock=True)
        if row["status"] == "committed":
            return {"status": "committed", "receipt": row["receipt"]}
        if row["status"] != "pending":
            raise HTTPException(409, "proposal no longer pending")
        try:
            with database() as erp:
                # Only the mock ERP can establish authoritative absence this way.
                erp.execute("SELECT pg_advisory_xact_lock(hashtext(%s))", (str(proposal_id),))
                receipt = read_erp(erp, row)
                if receipt is not None:
                    return reconcile(db, user, row, receipt)
                policy = db.execute("SELECT enabled FROM write_policy FOR SHARE").fetchone()
                if not policy["enabled"]:
                    db.execute("UPDATE proposal SET status = 'approved' WHERE id = %s", (proposal_id,))
                    audit(db, user, "execution_stopped", proposal_id)
                    return JSONResponse({"reason": "writes_disabled"}, 409)
                if reason := eligibility(db, row):
                    return stale(db, user, row, reason)
                receipt = write_erp(erp, row)
        except psycopg.OperationalError:
            audit(db, user, "erp_result_unknown", proposal_id)
            return JSONResponse({"status": "pending", "reason": "erp_result_unknown"}, 202)
        if lose_receipt:
            audit(db, user, "erp_result_unknown", proposal_id)
            return JSONResponse({"status": "pending", "reason": "receipt_lost"}, 202)
        return reconcile(db, user, row, receipt)


@app.put("/write-policy")
def set_write_policy(body: WritePolicy, user: Identity):
    require(user, "operator")
    with database() as db:
        db.execute("UPDATE write_policy SET enabled = %s", (body.enabled,))
        audit(db, user, "write_policy_changed", "global-write-switch", {"enabled": body.enabled})
    return {"enabled": body.enabled}


@app.post("/inventory-events")
def inventory_event(body: InventoryEvent, user: Identity):
    require(user, "operator")
    if body.observed_at > datetime.now(timezone.utc):
        raise HTTPException(422, "future observations are not accepted")
    with database() as db:
        inserted = db.execute(
            """INSERT INTO inventory_event (tenant, event_id, sku, warehouse, available, observed_at)
               VALUES (%s, %s, %s, %s, %s, %s) ON CONFLICT DO NOTHING RETURNING event_id""",
            (user[0], body.event_id, body.sku, body.warehouse, body.available, body.observed_at),
        ).fetchone()
        if inserted is None:
            same_event = db.execute(
                """SELECT 1 FROM inventory_event WHERE tenant = %s AND event_id = %s
                   AND sku = %s AND warehouse = %s AND available = %s AND observed_at = %s""",
                (user[0], body.event_id, body.sku, body.warehouse, body.available, body.observed_at),
            ).fetchone()
            if same_event is None:
                raise HTTPException(409, "inventory event identity conflict")
            return {"applied": False, "reason": "duplicate"}
        changed = db.execute(
            """INSERT INTO inventory (tenant, sku, warehouse, available, observed_at)
               VALUES (%s, %s, %s, %s, %s)
               ON CONFLICT (tenant, sku, warehouse) DO UPDATE
               SET available = excluded.available, observed_at = excluded.observed_at,
                   version = inventory.version + 1
               WHERE inventory.observed_at < excluded.observed_at RETURNING version""",
            (user[0], body.sku, body.warehouse, body.available, body.observed_at),
        ).fetchone()
        audit(db, user, "inventory_event_recorded", body.event_id, {"applied": changed is not None})
    return {"applied": changed is not None, "reason": "current" if changed else "late"}


@app.get("/audit")
def audit_log(user: Identity):
    require(user, "operator")
    with database() as db:
        return db.execute(
            """SELECT actor, event, target, details, recorded_at FROM operation_audit
               WHERE tenant = %s ORDER BY id DESC LIMIT 100""",
            (user[0],),
        ).fetchall()
