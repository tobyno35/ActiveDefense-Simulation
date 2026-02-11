import socket
import datetime
import logging
import os

# Professional logging configuration
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
LOG_FILE = os.path.join(PROJECT_ROOT, "logs/access_attempts.log")
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - [THREAT_DETECTED] - %(message)s'
)

def start_honeypot(host='0.0.0.0', port=2222):
    """
    Simulates an open service and logs unauthorized connection attempts.
    """
    try:
        # Create a TCP/IP socket
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        # Bind to the address and port
        server_socket.bind((host, port))
        server_socket.listen(5)
        
        print(f"[*] Active Defense Simulation active on {host}:{port}")
        print(f"[*] Monitoring for incoming traffic. Logs: {LOG_FILE}")

        while True:
            # Wait for a connection
            client_socket, addr = server_socket.accept()
            timestamp = datetime.datetime.now().isoformat()
            
            log_msg = f"Inbound connection from {addr[0]}:{addr[1]}"
            print(f"[!] {log_msg}")
            logging.info(log_msg)

            # Optional: Send a professional-looking banner to entice the attacker
            client_socket.send(b"SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5\r\n")

            # Receive data (capture the payload/credentials attempt)
            try:
                data = client_socket.recv(1024)
                if data:
                    payload_log = f"Payload from {addr[0]}: {data.hex()}"
                    logging.info(payload_log)
                    print(f"    [+] Payload captured.")
            except Exception as e:
                logging.error(f"Error receiving data: {e}")

            client_socket.close()

    except KeyboardInterrupt:
        print("\n[*] Shutting down Active Defense Simulation.")
    except Exception as e:
        print(f"[!] Critical Error: {e}")
        logging.critical(f"System failure: {e}")

if __name__ == "__main__":
    # Note: Ports below 1024 require root privileges. 
    # Using 2222 for simulation to avoid permission issues.
    start_honeypot(port=2222)
