# 🛡️ Linux-Kernel-Canary

An ultra-lightweight, high-performance honey-token tripwire framework that integrates directly with the Linux kernel's `inotify` subsystem. The tool monitors sensitive honeypot deployment files silently with 0% CPU consumption, capturing malicious or unauthorized execution behaviors in real-time.

👑 **Core Developer:** Sudais Ahmad Durani

---

## 🔬 Core Integration Layer

Unlike classic polling scripts that constantly loop and consume valuable hardware processing power, this canary leverages direct C-bindings to load the standard Linux system library (`libc`). It registers a hardware inode file descriptor monitor directly into the kernel's native event-driven architecture.

- **Zero Footprint:** Remains completely dormant until woken up by kernel-level interrupts.
- **Process Fingerprinting:** Automatically tracks and strips down process execution paths to isolate intruders.
- **Immediate Response:** Automatically integrates audio frequency alerts to flag active system manipulation.

---

## 📥 Deployment Instructions

### System Execution
Fire up the script within your sandbox environment using Python:

```bash
python3 canary.py
