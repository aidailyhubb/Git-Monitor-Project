from flask import Flask, request
import subprocess
import os

app = Flask(__name__)

# 👉 Change this to your project folder path
REPO_PATH = "C:/COLLEGE/NSP"

# Home route (for testing)
@app.route('/')
def home():
    return "Server is running!"

# Webhook route
@app.route('/webhook', methods=['GET', 'POST'])
def webhook():
    try:
        os.chdir(REPO_PATH)

        # Run git pull
        result = subprocess.run(["git", "pull"], capture_output=True, text=True)

        print("Git Output:\n", result.stdout)
        print("Git Error:\n", result.stderr)

        return "Updated Successfully", 200

    except Exception as e:
        print("Error:", str(e))
        return "Update Failed", 500

if __name__ == '__main__':
    app.run(port=5000)