from flask import (
    Flask,
    render_template,
    request,
    send_file
)

import os

from config import (
    UPLOAD_FOLDER,
    OUTPUT_FOLDER,
    TEMP_FOLDER,
    MAX_CONTENT_LENGTH
)

from utils.helper import (
    allowed_file,
    unique_filename
)

from utils.pitch import change_pitch
from utils.karaoke import make_karaoke

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["OUTPUT_FOLDER"] = OUTPUT_FOLDER
app.config["TEMP_FOLDER"] = TEMP_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

# Create folders
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(TEMP_FOLDER, exist_ok=True)


# ---------------------------------
# Home Page
# ---------------------------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------------------------
# Process Audio
# ---------------------------------
@app.route("/process", methods=["POST"])
def process():

    if "audio" not in request.files:
        return "No file uploaded."

    file = request.files["audio"]

    if file.filename == "":
        return "No file selected."

    if not allowed_file(file.filename):
        return "Unsupported file type."

    # Generate unique filename
    filename = unique_filename(file.filename)

    input_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    file.save(input_path)

    mode = request.form.get("mode")
    pitch = request.form.get("pitch", 0)

    # -----------------------------
    # Pitch Changer
    # -----------------------------
    if mode == "pitch":

        output_filename = f"pitch_{filename.rsplit('.',1)[0]}.wav"

        output_path = os.path.join(
            app.config["OUTPUT_FOLDER"],
            output_filename
        )

        change_pitch(
            input_path,
            output_path,
            float(pitch)
        )

        return send_file(
            output_path,
            as_attachment=True
        )

    # -----------------------------
    # AI Karaoke
    # -----------------------------
    elif mode == "karaoke":

        karaoke_file, vocals_file = make_karaoke(input_path)

        return f"""
        <h1>✅ Karaoke Generated Successfully!</h1>

        <p>Your files are ready.</p>

        <a href="/download/karaoke">
            🎵 Download Karaoke
        </a>

        <br><br>

        <a href="/download/vocals">
            🎤 Download Vocals
        </a>

        <br><br>

        <a href="/">
            ⬅ Back to Home
        </a>
        """

    else:
        return "Invalid processing mode."


# ---------------------------------
# Download Karaoke
# ---------------------------------
@app.route("/download/karaoke")
def download_karaoke():

    return send_file(
        os.path.join(
            OUTPUT_FOLDER,
            "karaoke.wav"
        ),
        as_attachment=True
    )


# ---------------------------------
# Download Vocals
# ---------------------------------
@app.route("/download/vocals")
def download_vocals():

    return send_file(
        os.path.join(
            OUTPUT_FOLDER,
            "vocals.wav"
        ),
        as_attachment=True
    )


# ---------------------------------
# Run Flask
# ---------------------------------
if __name__ == "__main__":
    app.run(debug=True)