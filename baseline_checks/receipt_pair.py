"""Observe a normal pair of simulated deliveries in the receiving ledger."""
from faultdomain import scenario
from faultdomain.delivery import DeliveryEngine


case = scenario.build()
engine = DeliveryEngine(case.world)
primary = case.lease("L-PRIMARY")
backup = case.lease("L-BACKUP")
assert case.world.resolve(primary).domains.isdisjoint(case.world.resolve(backup).domains)

for label, lease, start, end in (
    ("day-check", primary, "pa-src", "pb-dst"),
    ("evening-check", backup, "pa-src-2", "pb-dst-2"),
):
    result = engine.deliver(label, "SRC", "DST", lease, start, end)
    assert result.ok, result.reason
    assert case.world.records_for("DST", label), label

print("Both symbolic deliveries arrive with a traceable receiving record.")
