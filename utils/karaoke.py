import subprocess
import os
from pydub import AudioSegment


def make_karaoke(input_file):
    """
    Runs Demucs to separate vocals and instruments.
    Creates:
        outputs/karaoke.wav
        outputs/vocals.wav
    Returns both file paths.
    """

    # Run Demucs
    subprocess.run(
        [
            "python",
            "-m",
            "demucs",
            input_file
        ],
        check=True
    )

    # Get filename without extension
    filename = os.path.splitext(
        os.path.basename(input_file)
    )[0]

    # Folder created by Demucs
    folder = os.path.join(
        "separated",
        "htdemucs",
        filename
    )

    # Paths of separated stems
    vocals_path = os.path.join(folder, "vocals.wav")
    drums_path = os.path.join(folder, "drums.wav")
    bass_path = os.path.join(folder, "bass.wav")
    other_path = os.path.join(folder, "other.wav")

    # Load stems
    vocals = AudioSegment.from_file(vocals_path)
    drums = AudioSegment.from_file(drums_path)
    bass = AudioSegment.from_file(bass_path)
    other = AudioSegment.from_file(other_path)

    # Mix instrumental
    karaoke = drums.overlay(bass)
    karaoke = karaoke.overlay(other)

    # Ensure outputs folder exists
    os.makedirs("outputs", exist_ok=True)

    karaoke_output = os.path.join(
        "outputs",
        "karaoke.wav"
    )

    vocals_output = os.path.join(
        "outputs",
        "vocals.wav"
    )

    # Export files
    karaoke.export(
        karaoke_output,
        format="wav"
    )

    vocals.export(
        vocals_output,
        format="wav"
    )

    return karaoke_output, vocals_output