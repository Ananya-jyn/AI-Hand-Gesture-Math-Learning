from http.server import HTTPServer, SimpleHTTPRequestHandler
from threading import Thread, Lock
import json
import time

latest_count = None
last_update_time = 0

count_lock = Lock()


class HandGestureServer(SimpleHTTPRequestHandler):

    def do_POST(self):

        global latest_count, last_update_time

        if self.path == "/finger-count":

            try:
                length = int(self.headers["Content-Length"])
                data = json.loads(self.rfile.read(length))

                count = int(data.get("count", 0))

                if 0 <= count <= 10:

                    with count_lock:
                        latest_count = count
                        last_update_time = time.monotonic()

                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"Received")

            except (ValueError, KeyError, json.JSONDecodeError):
                self.send_error(400, "Invalid finger count")

        else:
            self.send_error(404)


def start_server():

    server = HTTPServer(
        ("localhost", 8000),
        HandGestureServer
    )

    thread = Thread(
        target=server.serve_forever,
        daemon=True
    )

    thread.start()

    print("AI Hand Gesture Math Learning camera connection is ready!")

    return server


def get_stable_finger_count(stable_seconds=0.8):

    with count_lock:

        if latest_count is None:
            return None

        if time.monotonic() - last_update_time >= stable_seconds:
            return latest_count

    return None