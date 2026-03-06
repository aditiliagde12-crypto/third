from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return render_template(
        'home.html',
        user="Aditi",
        time=datetime.now().strftime("%H:%M:%S"),
        tasks=["Study Flask", "Build Website", "Practice Python"]
    )

if __name__ == '__main__':
    app.run(debug=True)