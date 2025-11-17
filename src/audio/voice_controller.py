import subprocess
import vosk
import json

class VoiceController:
    def __init__(self, model_path, device="plughw:3,0", rate=16000, chunk_size=4000):
        """
        model_path : path to Vosk model
        device : ALSA device string (plughw:card,device)
        rate : sampling rate in Hz
        chunk_size : number of bytes to read per iteration
        """
        self.model = vosk.Model(model_path)
        self.recognizer = vosk.KaldiRecognizer(self.model, rate)
        self.device = device
        self.rate = rate
        self.chunk_size = chunk_size

        # start arecord as subprocess
        self.arecord_proc = subprocess.Popen(
            [
                "arecord",
                "-D", self.device,
                "-f", "S16_LE",
                "-c", "1",            # mono
                "-r", str(self.rate),
                "-q"
            ],
            stdout=subprocess.PIPE,
            bufsize=10**8
        )

    def listen(self):
        """
        Reads audio chunk from microphone and returns Vosk recognition result
        """
        data = self.arecord_proc.stdout.read(self.chunk_size)
        if len(data) == 0:
            return None

        if self.recognizer.AcceptWaveform(data):
            return json.loads(self.recognizer.Result())
        else:
            return json.loads(self.recognizer.PartialResult())
        
    def speak(self, text):
        """
        Uses espeak to output text to the speaker.
        """
        subprocess.run(["espeak", "-s", "140", text])

    def close(self):
        """
        Terminates the arecord subprocess
        """
        if self.arecord_proc:
            self.arecord_proc.terminate()
            self.arecord_proc = None
