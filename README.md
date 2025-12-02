# Simple Python File Integrity Monitor (FIM)

A lightweight cybersecurity tool written in Python that monitors a specific directory for unauthorized changes, simulating a basic File Integrity Monitoring system.

## Features
- **Baseline Creation:** Calculates SHA-256 hashes of files to establish a trusted state.
- **Real-Time Monitoring:** Continuously scans files for modifications.
- **Incident Detection:** Alerts on **New Files**, **Deleted Files**, and **Modified Files** (Integrity Compromise).

## Usage

1. Clone the repository or download `monitor.py`.
2. Create a folder named `target_files` in the same directory.
3. Run the script:
   ```bash
   python mpnitor.py
