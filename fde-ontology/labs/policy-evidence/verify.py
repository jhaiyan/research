"""Minimal policy-evidence contract with synthetic documents and trusted identities."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Policy:
    id: str
    version: int
    tenant: str
    roles: frozenset[str]
    start: date
    end: date | None
    topic: str
    clause: str
    max_refund_cents: int

    @property
    def reference(self):
        return f"{self.id}@{self.version}#{self.clause}"


POLICIES = (
    Policy("N-REFUND", 1, "north", frozenset({"support"}), date(2026, 1, 1), date(2026, 7, 1), "refund", "4", 2500),
    Policy("N-REFUND", 2, "north", frozenset({"support"}), date(2026, 7, 1), None, "refund", "4", 3000),
    Policy("N-EXCEPTION", 1, "north", frozenset({"risk"}), date(2026, 1, 1), None, "refund", "2", 9000),
    Policy("S-REFUND", 1, "south", frozenset({"support"}), date(2026, 1, 1), None, "refund", "1", 5000),
)


def retrieve(tenant, role, effective_date, topic):
    return {
        item.reference: item for item in POLICIES
        if item.tenant == tenant
        and role in item.roles
        and item.start <= effective_date
        and (item.end is None or effective_date < item.end)
        and item.topic == topic
    }


def verify_claim(evidence, reference, claimed_max_cents):
    policy = evidence.get(reference)
    if policy is None:
        return "escalate", "reference_not_retrieved"
    if policy.max_refund_cents != claimed_max_cents:
        return "escalate", "claim_unsupported"
    return "verified", reference


def main():
    earlier = retrieve("north", "support", date(2026, 6, 30), "refund")
    current = retrieve("north", "support", date(2026, 7, 1), "refund")
    assert tuple(earlier) == ("N-REFUND@1#4",)
    assert tuple(current) == ("N-REFUND@2#4",)
    assert verify_claim(current, "N-REFUND@2#4", 3000) == ("verified", "N-REFUND@2#4")
    assert verify_claim(current, "N-REFUND@2#4", 9000) == ("escalate", "claim_unsupported")
    for forbidden in ("N-REFUND@1#4", "N-EXCEPTION@1#2", "S-REFUND@1#1", "invented"):
        assert verify_claim(current, forbidden, 3000) == ("escalate", "reference_not_retrieved")
    assert not retrieve("north", "guest", date(2026, 7, 1), "refund")
    print("通过 · 版本交界、租户与角色隔离、可信引用、错误数值和转人工")


if __name__ == "__main__":
    main()
