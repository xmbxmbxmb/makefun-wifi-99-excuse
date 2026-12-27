# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'I froze your 4.8 GB upload at 99% because you shoved me beside a radiator, and now I own your deadline.'
assert 1 <= len(ENTRY) <= 180

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-wifi-99-excuse.
# Revision alpha for makefun-wifi-99-excuse.
# Revision beta for makefun-wifi-99-excuse.
# Revision beta for makefun-wifi-99-excuse.
