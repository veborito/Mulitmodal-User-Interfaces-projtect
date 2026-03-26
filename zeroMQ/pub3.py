import zmq
import time

context = zmq.Context()
socket = context.socket(zmq.PUB)
socket.bind("tcp://*:5557") # Port for Color

while True:
    socket.send_string(f"Some speech")

