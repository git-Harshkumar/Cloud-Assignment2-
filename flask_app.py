from flask import Flask, jsonify
import threading
import time

app = Flask(__name__)

def background_task(task_name):
    for i in range(1, 6):
        print(f"{task_name}: {i}")
        time.sleep(1)

@app.route("/")
def home():
    return "Flask Multithreading Application"

@app.route("/start")
def start_threads():
    thread1 = threading.Thread(
        target=background_task,
        args=("Task 1",)
    )

    thread2 = threading.Thread(
        target=background_task,
        args=("Task 2",)
    )

    thread1.start()
    thread2.start()

    return jsonify({
        "message": "Two threads started successfully"
    })

if __name__ == "__main__":
    app.run(debug=True)