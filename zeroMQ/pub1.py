import zmq
import time
import random

context = zmq.Context()
socket = context.socket(zmq.PUB)
socket.bind("tcp://*:5555") # Port for Color

while True:
    color = random.choice(["Red", "Green", "Blue"])
    # Label the message with a "Topic"
    socket.send_string(f"COLOR {color}")

