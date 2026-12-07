"""Run once against a fresh lab database. Uses only the Python standard library."""

import json
import os
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = os.getenv("LAB_URL", "http://127.0.0.1:8000")
PLANNER = "north-planner"
APPROVER = "north-approver"
OPERATOR = "north-operator"


def call(method, path, token=None, body=None, allowed=(200,)):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(body).encode() if body is not None else None
    request = Request(f"{BASE}{path}", data, headers, method=method)
    try:
        response = urlopen(request, timeout=12)
    except HTTPError as error:
        response = error
    with response:
        payload = json.load(response)
        assert response.status in allowed, (method, path, response.status, payload)
    return payload


def draft(order_id):
    evidence = call("GET", f"/orders/{order_id}", PLANNER)
    versions = {key: evidence[key] for key in ("order_version", "inventory_version")}
    created = call("POST", f"/orders/{order_id}/proposals", PLANNER, versions, (201,))
    duplicate = call("POST", f"/orders/{order_id}/proposals", PLANNER, versions)
    assert duplicate["id"] == created["id"]
    return f"/proposals/{created['id']}"


def main():
    call("GET", "/health")
    call("GET", "/orders/O-100", allowed=(401, 403))
    north = call("GET", "/orders/O-100", "north-reader")
    south = call("GET", "/orders/O-100", "south-planner")
    assert (north["shortage"], south["shortage"]) == (12, 10)
    call("GET", "/orders/O-900", PLANNER, allowed=(404,))
    assert call("GET", "/orders/O-100/recommendation", PLANNER)["decision"] == "draft"
    assert call("GET", "/orders/O-400/recommendation", PLANNER)["decision"] == "observe"
    assert call("GET", "/orders/O-500/recommendation", PLANNER)["decision"] == "escalate"
    print("通过 · 身份、租户隔离、缺货、足货与数据过期")

    normal = draft("O-100")
    call("POST", f"{normal}/execute", APPROVER, allowed=(409,))
    call("POST", f"{normal}/approve", PLANNER, allowed=(403,))
    call("POST", f"{normal}/approve", "south-approver", allowed=(404,))
    call("POST", f"{normal}/approve", APPROVER)
    call("POST", f"{normal}/execute", "north-reader", allowed=(403,))
    with ThreadPoolExecutor(max_workers=2) as workers:
        requests = [
            workers.submit(call, "POST", f"{normal}/execute", APPROVER, allowed=(200, 202))
            for _ in range(2)
        ]
        results = [request.result() for request in requests]
    final = call("POST", f"{normal}/execute", APPROVER)
    assert final["status"] == "committed", final
    assert all(result.get("receipt", final["receipt"]) == final["receipt"] for result in results)
    print("通过 · 草稿去重、隔离、审批、并发执行和重试")

    changed = draft("O-200")
    call("POST", f"{changed}/approve", APPROVER)
    seed = call("GET", "/orders/O-200", PLANNER)
    now = datetime.now(timezone.utc)
    current = {
        "event_id": "verification-current",
        "sku": "SKU-02",
        "warehouse": "WH-1",
        "available": 10,
        "observed_at": now.isoformat(),
    }
    assert call("POST", "/inventory-events", OPERATOR, current)["applied"]
    assert call("POST", "/inventory-events", OPERATOR, current)["reason"] == "duplicate"
    call("POST", "/inventory-events", OPERATOR, {**current, "available": 11}, (409,))
    earlier_observation = datetime.fromisoformat(seed["observed_at"])
    valid_at = earlier_observation + (now - earlier_observation) / 2
    known_before = datetime.now(timezone.utc)
    late = {
        **current,
        "event_id": "verification-late",
        "available": 1,
        "observed_at": valid_at.isoformat(),
    }
    assert call("POST", "/inventory-events", OPERATOR, late)["reason"] == "late"
    history = "/orders/O-200/inventory-as-of?"
    before = urlencode({"valid_at": valid_at.isoformat(), "known_at": known_before.isoformat()})
    after = urlencode({"valid_at": valid_at.isoformat(), "known_at": datetime.now(timezone.utc).isoformat()})
    assert call("GET", history + before, PLANNER)["observation"]["available"] == seed["available"]
    assert call("GET", history + after, PLANNER)["observation"]["event_id"] == late["event_id"]
    call("GET", history + after, "south-planner", allowed=(404,))
    assert call("GET", "/orders/O-200", PLANNER)["available"] == 10
    assert call("POST", f"{changed}/execute", APPROVER, allowed=(409,))["reason"] == "snapshot_changed"
    print("通过 · 去重、冲突、迟到事件与审批后库存变化")

    stopped = draft("O-300")
    call("POST", f"{stopped}/approve", APPROVER)
    call("PUT", "/write-policy", OPERATOR, {"enabled": False})
    assert call("POST", f"{stopped}/execute", APPROVER, allowed=(409,))["reason"] == "writes_disabled"
    call("PUT", "/write-policy", OPERATOR, {"enabled": True})
    unknown = call("POST", f"{stopped}/execute?lose_receipt=true", APPROVER, allowed=(202,))
    assert unknown["status"] == "pending"
    receipt = call("POST", f"{stopped}/execute", APPROVER)
    assert receipt["status"] == "committed"

    resumed = draft("O-700")
    call("POST", f"{resumed}/approve", APPROVER)
    deferred = call("POST", f"{resumed}/execute?pause_before_dispatch=true", APPROVER, allowed=(202,))
    assert deferred == {"status": "pending", "reason": "dispatch_deferred"}
    assert call("POST", f"{resumed}/execute", APPROVER)["status"] == "committed"

    audit = call("GET", "/audit", OPERATOR)
    for path in (normal, stopped, resumed):
        events = [row["event"] for row in audit if row["target"] == path.rsplit("/", 1)[1]]
        assert events.count("erp_receipt_confirmed") == 1
        assert events.count("execution_intent_recorded") == (2 if path == stopped else 1)
    assert any(row["event"] == "execution_stopped" for row in audit)
    assert any(row["event"] == "erp_result_unknown" for row in audit)
    print("通过 · 停止写入、疑似结果丢失、派发前恢复、状态对账与审计")


if __name__ == "__main__":
    main()
