from flask import Flask, render_template
import subprocess
import threading

app = Flask(__name__)

# Function to run the script in the background
def run_script_in_background():
    subprocess.run(['python', 'main.py'])

# Route to render the "classic 404 page" style homepage and run the script
@app.route('/')
def home():
    # Run the script in the background
    threading.Thread(target=run_script_in_background).start()
    
    # Render a 404-style page for the homepage
    return render_template('404.html')

if __name__ == '__main__':
    app.run(debug=True)
