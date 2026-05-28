import whisper
import subprocess


print("LOADING MODEL...")

model = whisper.load_model("base")

print("MODEL LOADED")


def transcribe_audio(audio_file):

    try:

        print("\nCONVERTING AUDIO...")

        subprocess.run(
            [
                "ffmpeg",
                "-i",
                audio_file,
                "converted.wav",
                "-y"
            ],
            check=True
        )

        print("AUDIO CONVERTED")

        print("\nSTARTING TRANSCRIPTION...")

        result = model.transcribe(
            "converted.wav",
            fp16=False
        )

        print("\nDETECTED LANGUAGE:")
        print(result["language"])

        print("\nTRANSCRIBED TEXT:")
        print(result["text"])

        return result["text"]

    except Exception as e:

        print("\nVOICE ERROR:")
        print(str(e))

        return ""