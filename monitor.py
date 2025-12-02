import hashlib
import os
import time

# config
TARGET_FOLDER = "./target_files"
BASELINE_FILE = "baseline.txt"

def calculate_hash(file_path):
    """calc hash (sha256)"""
    sha256_hash = hashlib.sha256()
    try:
        # read binary (rb) to avoid messing up non-text files
        with open(file_path, "rb") as f:
            # read in 4k chunks (ram friendly)
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

def create_baseline():
    """snapshots current state"""
    # nuke old baseline if exists
    if os.path.exists(BASELINE_FILE):
        os.remove(BASELINE_FILE)

    print("\n[+] Creating new baseline...")
    
    with open(BASELINE_FILE, "w") as f:
        for root, dirs, files in os.walk(TARGET_FOLDER):
            for file in files:
                file_path = os.path.join(root, file)
                file_hash = calculate_hash(file_path)
                # save format: path|hash
                f.write(f"{file_path}|{file_hash}\n")
                print(f"    -> indexed: {file_path}")
    
    print(f"[OK] Baseline ready: {BASELINE_FILE}")

def start_monitoring():
    """continuous monitoring loop"""
    print(f"\n[*] MONITORING STARTED... (CTRL+C to stop)")
    
    # 1. load baseline to mem
    baseline_dict = {}
    if not os.path.exists(BASELINE_FILE):
        print("[!] ERROR: No baseline found. Run option 'A' first.")
        return

    with open(BASELINE_FILE, "r") as f:
        for line in f:
            path, original_hash = line.strip().split("|")
            baseline_dict[path] = original_hash

    # 2. infinite loop
    while True:
        time.sleep(1.5) # sleep bit to save cpu
        
        # track current files to detect deletions
        current_files_scanned = [] 

        for root, dirs, files in os.walk(TARGET_FOLDER):
            for file in files:
                file_path = os.path.join(root, file)
                current_hash = calculate_hash(file_path)
                current_files_scanned.append(file_path)

                # check 1: new file?
                if file_path not in baseline_dict:
                     print(f"[ALARM] ⚠️ NEW FILE DETECTED: {file_path}")
                     
                # check 2: modified?
                elif baseline_dict[file_path] != current_hash:
                     print(f"[ALARM] 🚨 INTEGRITY COMPROMISED: {file_path}")

        # check 3: deleted?
        for path in baseline_dict:
            if path not in current_files_scanned:
                print(f"[ALARM] ❌ FILE DELETED: {path}")

def main():
    print("\n### PY FIM v1.0 ###")
    print("A) Create Baseline")
    print("B) Start Monitoring")
    
    choice = input("\nSelect (A/B): ").upper()
    
    if choice == "A":
        create_baseline()
    elif choice == "B":
        start_monitoring()
    else:
        print("Invalid opt.")

if __name__ == "__main__":
    main()