import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav

duration = 10
sample_rate = 16000

audio = sd.rec(int(duration*sample_rate), samplerate=sample_rate,channels=1,dtype='int16')
sd.wait()

wav.write("output.wav", sample_rate, audio)
