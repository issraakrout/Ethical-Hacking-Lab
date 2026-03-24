# Ethical Hacking Lab — Attack & Defense

A full attack/defense cybersecurity lab built.
I am both the attacker (Kali Linux) and the defender (Suricata IDS).

## Lab Network
| Machine | IP | Role |
|---|---|---|
| Kali Linux | 10.0.1.7 | Attacker |
| Metasploitable 3 | 10.0.1.8 | Target |
| Windows 10 | 10.0.1.2 | Target |

## Attacks Performed
| Attack | Tool | Result |
|---|---|---|
| Network recon | Nmap | 7 services discovered |
| SSH brute force | Hydra | vagrant:vagrant cracked |
| Shell access | SSH | Full system control |
| SQL injection | Manual | Full database dumped |

## Defense Layer
- Suricata IDS — 387 alerts generated
- Custom Python SIEM dashboard (Flask)
- Real-time alert visualization

## Tools Used
- Kali Linux
- Nmap
- Hydra
- Metasploit Framework
- Suricata IDS 8.0.4
- Python + Flask

## Disclaimer
This lab is 100% isolated on a VirtualBox NAT network.
No real systems were harmed.
