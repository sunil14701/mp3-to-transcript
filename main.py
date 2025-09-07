import whisper

# Load the model
model = whisper.load_model("base")  # options: tiny, base, small, medium, large

# Transcribe an audio file
result = model.transcribe("audio.mp3")

print(result["text"])
