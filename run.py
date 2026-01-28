# run.py
"""
This script is used to run the Pinaka-GPT application.
"""

from pinaka_gpt.app import app

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
