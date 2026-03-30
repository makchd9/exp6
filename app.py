from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Name: Daksh Shah</h1>
    <h2>AppID: 2405709</h2>
    <h3>Hobbies: Coding, Cars, Music</h3>
    """

if __name__ == "__main__":
    print("Name: Daksh Shah")
    print("AppID: 2405709")
    print("Hobbies: Coding, Cars, Music")
    app.run(host="0.0.0.0", port=5001)
