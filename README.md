# Active Defense Simulation Engine

## Overview
This repository contains a Python-based **Low-Interaction Honeypot (LIH)** designed for network security research and threat intelligence gathering. The system emulates common service banners (e.g., SSH) to identify automated scanning activity and unauthorized connection attempts.

## Strategic Purpose
The goal of this project is to implement **Active Defense** principles:
- **Threat Detection:** Identifying reconnaissance activity before an actual exploit occurs.
- **Payload Analysis:** Capturing and logging hexadecimal data sent by bots or attackers.
- **Behavioral Profiling:** Monitoring the frequency and origin of unauthorized traffic.

## Project Structure
- `src/`: Core logic for the service emulator.
- `logs/`: Directory for capturing and storing threat data.
- `docs/`: Technical documentation and research notes.

## Technical Implementation
The engine utilizes Python's `socket` library to establish a TCP listener. Upon connection, it serves a standard OpenSSH banner to mimic a real environment, then captures any data sent by the client (payloads) before terminating the connection.

## Usage
### Deployment
To start the monitoring service:
```bash
python3 src/honeypot.py
```

### Simulation / Testing
To simulate an attack or probe from a different terminal:
```bash
nmap -sV -p 2222 localhost
```

## Security Considerations
- **Isolation:** This tool is intended for research in controlled environments.
- **Port Selection:** High ports (e.g., 2222) are used to demonstrate functionality without requiring elevated privileges.
- **Risk Mitigation:** As a low-interaction honeypot, this script does not execute any received data, preventing common Remote Code Execution (RCE) vectors.
