import zmq

context = zmq.Context()
socket = context.socket(zmq.SUB)

# Connect to all three publishers
socket.connect("tcp://localhost:5555") # Color
socket.connect("tcp://localhost:5556") # Gesture
socket.connect("tcp://localhost:5557") # Speech

# Subscribe to EVERYTHING (empty string means "all topics")
socket.setsockopt_string(zmq.SUBSCRIBE, "")

print("Monitor started. Waiting for nodes...")

while True:
    message = socket.recv_string()
    topic, data = message.split(" ", 1)
    
    print(f"[*] Received from {topic}: {data}")
    
    # Here is where your ViewModel logic lives:
    # if topic == "SPEECH" and data == "What_is_this":
    #    check_last_gesture() + check_last_color()
