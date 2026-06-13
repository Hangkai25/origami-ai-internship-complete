import hashlib
import json
import time

class SEOMAuditChain:
    def __init__(self):
        self.chain = []
        self.prev_hash = "0" * 64

    def log(self, observation, action, rules_checked, passed, sigma_total):
        obs_hash = hashlib.sha256(json.dumps(observation, sort_keys=True, default=str).encode()).hexdigest()
        entry = {
            "timestamp": time.time(),
            "obs_hash": obs_hash,
            "action": list(action) if hasattr(action, "__iter__") else action,
            "rules": list(rules_checked),
            "passed": bool(passed),
            "sigma": float(sigma_total),
            "prev_hash": self.prev_hash,
        }
        encoded = json.dumps(entry, sort_keys=True).encode()
        entry["hash"] = hashlib.sha256(encoded).hexdigest()
        self.prev_hash = entry["hash"]
        self.chain.append(entry)
        return entry

    def verify(self):
        for i in range(1, len(self.chain)):
            if self.chain[i]["prev_hash"] != self.chain[i - 1]["hash"]:
                return False, i
        return True, -1
