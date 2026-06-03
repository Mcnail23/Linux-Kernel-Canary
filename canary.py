import os
import sys
import struct
import select
import ctypes
from datetime import datetime

# Define standard Linux kernel inotify constants
IN_ACCESS = 0x00000001     # File was accessed (read)
IN_OPEN = 0x00000020       # File was opened
EVENT_FMT = 'iIII'         # Structural binary format for inotify events
EVENT_SIZE = struct.calcsize(EVENT_FMT)

def sound_alarm():
    """Triggers an electronic alarm frequency instantly through the soundcard."""
    os.system("speaker-test -t sine -f 1800 -l 1 > /dev/null 2>&1 &")

def main():
    # Define our honey-token bait file path
    target_dir = os.path.expanduser("~/Desktop/canary_tripwire")
    honey_file = os.path.join(target_dir, "keys_backup.txt")

    # Create the decoy file if it doesn't exist yet
    if not os.path.exists(honey_file):
        with open(honey_file, "w") as f:
            f.write("=== SSH & DEFI PRIVATE KEY BACKUP MATRIX ===\n")
            f.write("root_private_key: ghp_Z3mGSs4MIeaY302J0HZ3mGSs4PAIrLG7Ls8\n")
            f.write("solana_seed_phrase: alpha bravo charlie delta echo foxtrot golf hotel\n")
            
    print("┌────────────────────────────────────────────────────────┐")
    print("│         🛡️  KERNEL-LEVEL HONEY-TOKEN CANARY  🛡️         │")
    print(f"│  👑 DEVELOPER: SUDAIS AHMAD DURANI                     │")
    print("└────────────────────────────────────────────────────────┘")
    print(f"[+] Planting high-value bait file at: {honey_file}")
    print("[+] Hooking into Linux kernel inotify subsystem...")

    # Initialize the kernel inotify file descriptor using ctypes
    try:
        libc = ctypes.CDLL(None)
        inotify_fd = libc.inotify_init()
        if inotify_fd < 0:
            raise OSError("Failed to initialize inotify kernel descriptor.")
        
        # Attach a watch to our honeypot file for reads and opens
        watch_desc = libc.inotify_add_watch(inotify_fd, honey_file.encode('utf-8'), IN_ACCESS | IN_OPEN)
        if watch_desc < 0:
            raise OSError("Failed to attach watch handle to honey-token target.")
            
        print("[🎯] TRIPWIRE ARMED. Standing by silently (0% CPU usage)...")
        print("-" * 58)

        # Use select to wait on the kernel file descriptor without busy-waiting
        while True:
            r, _, _ = select.select([inotify_fd], [], [])
            if inotify_fd in r:
                # Read the structural event chunk back from the kernel buffer
                event_data = os.read(inotify_fd, 1024)
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                print(f"\n[🚨🚨🚨] TRIPWIRE BREACHED AT {timestamp}!")
                print(f"[!] Target File Interacted With!")
                
                # Fire the warning alarms immediately
                sound_alarm()
                
                # Hunt for who did it by checking the system's active access logs
                print("[🔍] Scanning system state logs for unauthorized process signatures...")
                os.system("lsof +D ~/Desktop/canary_tripwire 2>/dev/null | grep -v 'python3' | tail -n 3")
                print("-" * 58)

    except KeyboardInterrupt:
        print("\n[-] De-registering kernel handles. Canary deactivated safely, boss.")
        sys.exit(0)
    except Exception as e:
        print(f"[-] Critical failure: {e}")

if __name__ == "__main__":
    main()
