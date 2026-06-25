import time
import random
import csv
from datetime import datetime

print("Initializing EcoShield AI Live Log Generator...")

def generate_log_line():
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    ip_source = f"192.168.1.{random.randint(10, 250)}"
    packet_size = random.randint(40, 1500)
    request_count = random.randint(1, 15)
    
    # 10% chance to simulate an anomalous traffic spike
    if random.random() < 0.10:
        ip_source = f"10.0.72.{random.randint(1, 254)}"
        packet_size = random.randint(65000, 65535)
        request_count = random.randint(800, 1200)
        
    return [timestamp, ip_source, packet_size, request_count]

with open('network_logs.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Timestamp', 'SourceIP', 'PacketSize', 'RequestCount'])
    
    print("Generating green infrastructure traffic stream... Press Ctrl+C to stop.")
    try:
        for _ in range(120):  
            writer.writerow(generate_log_line())
            time.sleep(0.05)
        print("Log baseline data streaming simulation complete.")
    except KeyboardInterrupt:
        print("Generator stopped.")