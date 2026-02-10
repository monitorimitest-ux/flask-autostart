from flask import Flask, render_template
from main import run
import threading
import os

app = Flask(__name__)

LOCK_FILE = "/tmp/main_has_run.lock"

@app.route("/")
def home():
    if not os.path.exists(LOCK_FILE):
        # create lock so it runs only once per container
        open(LOCK_FILE, "w").close()

        threading.Thread(
            target=run,
            daemon=True
        ).start()

    return render_template("404.html")
