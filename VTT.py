import scipy.io.wavfile as wav
import sounddevice as sd
import whisper
SAMPLE_RATE=44100
DURATION=5
OUTPUT_FILE="recording.wav"
def record_audio():
  print(f"Recording for {DURATION} seconds... speak now!")
  audio=sd.rec(int(DURATION*SAMPLE_RATE),samplerate=SAMPLE_RATE,channels=1)
  sd.wait()
  wav.write(OUTPUT_FILE,SAMPLE_RATE,audio)
  print("Recording saved.")
def transcribe_audio():
  print("Loading Whisper model...")
  model=whisper.load_model("base")
  result=model.transcribe(OUTPUT_FILE)
  print("\nTranscribed Text:")
  print(result["text"])
if __name__=="__main__":
  record_audio()
  transcribe_audio()