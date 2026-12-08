"""Follow a regular topology report that completes after a domain responds."""
from faultdomain import scenario
from faultdomain.export_service import ExportStation, TopologyExportService


case = scenario.build()
service = TopologyExportService(case.world)
pair = ["L-PRIMARY", "L-BACKUP"]
service.mark_late("OP-C")
partial = ExportStation(service.export(pair))
assert partial.assemble("L-PRIMARY").ok
assert not partial.bundle.leases["L-BACKUP"].complete
assert not partial.assemble("L-BACKUP").ok

service.report_now("OP-C")
complete = ExportStation(service.export(pair))
assert complete.bundle.leases["L-BACKUP"].complete
assert complete.assemble("L-BACKUP").ok
assert complete.disjoint(*pair)[0]

print("A backup export becomes usable only when the ordinary late report arrives.")
