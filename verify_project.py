from pathlib import Path
import re

root = Path("Campus Network Architecture")
configs = root / "Device Configurations"
core = (configs / "CORE-RTR_Config.txt").read_text()
assert re.search(r"(?im)^router ospf +[0-9]+", core)
assert len(re.findall(r"(?im)^interface +gig", core)) >= 3
for block in ["ADMIN", "ACADEMIC", "HOSTEL"]:
    assert (configs / f"DIST-{block}_Config.txt").stat().st_size > 0
assert any(p.stat().st_size for p in root.rglob("*.pkt"))
print("Core routing declarations and lab assets verified.")
