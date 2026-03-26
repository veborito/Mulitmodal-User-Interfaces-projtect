import subprocess
import time
import sys

# List of your Python scripts (Nodes)
# Make sure these filenames match exactly what you saved!
nodes = [
    "zeroMQ/pub1.py",
    "zeroMQ/pub2.py",
    "zeroMQ/pub3.py",
    "zeroMQ/monitor.py"
]

processes = []

print("--- Multimodal Toolkit Launcher ---")
print(f"Starting {len(nodes)} nodes on separate CPU cores...")

try:
    for node in nodes:
        # Popen starts the process in the background without waiting
        p = subprocess.Popen([sys.executable, node])
        processes.append(p)
        print(f"[LAUNCHED] {node} (PID: {p.pid})")
        time.sleep(0.2) # Tiny delay to prevent port binding race conditions

    print("\nAll nodes are running. Press Ctrl+C to stop everything.\n")

    # Keep the launcher alive so it can monitor the children
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\n--- Shutting down toolkit ---")
    for p in processes:
        print(f"[KILLING] PID {p.pid}")
        p.terminate() # Gracefully stop each node
    print("Clean exit. Goodbye!")
