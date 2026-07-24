import librosa
import soundfile as sf
import os


def change_pitch(input_file, output_file, semitones):

    # Load audio
    y, sr = librosa.load(input_file, sr=None)

    # Pitch shift
    y_shifted = librosa.effects.pitch_shift(
        y=y,
        sr=sr,
        n_steps=float(semitones)
    )

    # Save output
    sf.write(output_file, y_shifted, sr)

    return output_file