# NAPALM Configuration Compare

Loads a candidate configuration, displays the pending diff, then asks for explicit confirmation before committing. This supports safer change control than immediately applying configuration.

**Requirements:** `napalm`  
**Run:** `python Scripts/napalm_compare_config.py 192.0.2.10 candidate.cfg`
