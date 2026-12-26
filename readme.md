# AIG Cybersecurity Job Simulation — Log4j Advisory & Ransomware Recovery

> A hands-on cybersecurity job simulation by AIG (via Forage) covering the full
> lifecycle of a Log4j incident: **vulnerability advisory → team identification →
> incident response → ransomware recovery via brute-force**.

This repository preserves the deliverables and working files from the simulation,
along with notes on what was done and what was learned.

---

## Scenario

A critical vulnerability was disclosed in Apache's Log4j library
(**CVE-2021-44228**, "Log4Shell", plus **CVE-2021-45046** and **CVE-2021-45105**).
The simulation runs through two connected tasks:

1. **Advisory** — Identify which AIG team owns the affected service, then send
   them a clear security advisory with impact and remediation steps.
2. **Recovery** — The vulnerability was exploited anyway. Ransomware encrypted a
   single confidential file. The CISO refused to pay the ransom, so the
   decryption key had to be brute-forced to recover the file.

---

## Task 1 — Log4j Security Advisory

![Task instructions and infrastructure list](./docs/task-instructions.png)

### What I did
- Read the CISA advisory **AA21-356A** (*Mitigating Log4Shell and Other Log4j-Related Vulnerabilities*).
- Cross-referenced AIG's **Infrastructure List** (shown above) to find which team
  owns the service running Log4j:
  - Only **Product Development → Product Development Staging Environment** lists
    **Log4j** in its installed services.
  - Team Lead: **John Doe (`product@email.com`)**.
- Drafted and sent a security advisory email to that team covering:
  - Vulnerability overview (what Log4j is)
  - Affected versions (`Log4j2 2.0-beta9` through `2.15.0`)
  - CVE references (CVE-2021-44228, CVE-2021-45046)
  - Risk & impact — **Critical**, remote code execution (RCE)
  - Remediation — inventory affected assets, upgrade to patched versions,
    monitor for exploitation, confirm back to the security team

### Files
| Path | Description |
|---|---|
| `report/Log4j-Related_Vulnerabilities.pdf` | Source advisory — CISA AA21-356A |
| `mail/log4j-email.txt` | Final advisory email sent to the Product Development Team |
| `docs/task-instructions.png` | Original task instructions + AIG infrastructure/service mapping table |

---

## Task 2 — Ransomware Recovery (Brute-Force)

### Scenario
An attacker exploited Log4j and installed ransomware on the server. The IDR team
contained the attack, but one file was encrypted. The CISO declined to pay the
ransom — no guarantee of decryption, and no guarantee the attacker wouldn't
return — so the decryption key had to be recovered by brute-forcing the
encrypted archive's password.

### What I did
- Completed a Python brute-force script using the standard library's `zipfile`
  module.
- Iterated through a wordlist (`rockyou.txt`), attempting extraction with each
  candidate password until the correct one was found.
- Successfully decrypted the archive and recovered the confidential document.

### How the script works
```python
from zipfile import ZipFile

def attempt_extract(zf_handle, password):
    try:
        zf_handle.extractall(pwd=password)
        return True
    except Exception:
        return False

def main():
    with ZipFile('enc.zip') as zf:
        with open('rockyou.txt', 'rb') as f:
            for line in f:
                password = line.strip()
                if attempt_extract(zf, password):
                    print(f"[+] Password found: {password.decode()}")
                    return
    print("[+] Password not found in list")

if __name__ == "__main__":
    main()
```

## Key points: 
- Passwords are read as bytes — ZipFile.extractall(pwd=...) expects bytes
in Python 3.
- line.strip() removes trailing newlines.
- Wrong passwords raise an exception, caught and ignored until the correct one
is found.

## Files
| Path	| Description |
`file/extract/bruteforce.py` |	Completed Python brute-force script
`file/extract/rockyou.txt` |	Password wordlist
`file/extract/enc.zip` |	Encrypted archive (ransomware output)
`file/extract/extracted file/ImportantFile.docx` |	Recovered confidential document

## Repository Structure
```
.
├── docs/
│   └── task-instructions.png
├── report/
│   └── Log4j-Related_Vulnerabilities.pdf
├── mail/
│   └── log4j-email.txt
├── file/
│   └── extract/
│       ├── bruteforce.py
│       ├── rockyou.txt
│       ├── enc.zip
│       └── extracted file/
│           └── ImportantFile.docx
└── README.md
```

## What I Learned
- Vulnerability advisories are operational documents. Reading CISA AA21-356A
and turning it into an email that a development team can act on — affected
versions, CVE IDs, severity, remediation, confirmation loop — is a real
security workflow.
- Asset-to-team mapping matters. A vulnerability is only actionable once you
know who owns the affected service. Matching installed services against
team contacts is part of the job.
- Incident response has a decision layer. The CISO's refusal to pay ransom
is a risk decision — no guarantee of decryption, no guarantee against repeat
attacks — and the technical response (brute-force recovery) follows from it.
- Python for security automation. Using zipfile + a wordlist to brute-force
an encrypted archive is a small but practical example of scripting a recovery
task.

## Notes
- Completed as part of the AIG Cybersecurity Job Simulation on
Forage.
- All company/team names and the "confidential document" are simulated scenario
content.
- rockyou.txt here is a truncated wordlist used for the exercise.
