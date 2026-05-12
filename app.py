from flask import Flask, render_template, request, send_file
from gtts import gTTS
import os

app = Flask(__name__)

if not os.path.exists("static"):
    os.makedirs("static")

@app.route("/", methods=["GET", "POST"])
def index():
    audio_file = None
    text = ""
    lang = "en"

    if request.method == "POST":
        text = request.form.get("text", "")
        lang = request.form.get("lang", "en")

        if text.strip():
            tts = gTTS(text=text, lang=lang)
            tts.save("static/output.mp3")
            audio_file = "output.mp3"

    return render_template("index.html", audio_file=audio_file, text=text, lang=lang)

@app.route("/download")
def download():
    return send_file("static/output.mp3", as_attachment=True, download_name="speech.mp3")

if __name__ == "__main__":
    app.run(debug=True)
