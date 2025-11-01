import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np


filename = "D:/analyse-audio/data/Ce monde.mp3"
y, sr = librosa.load(filename, sr=None)

plt.figure(figsize=(10, 4))
librosa.display.waveshow(y, sr=sr)
plt.title('Signal audio')
plt.xlabel('Temps (s)')
plt.ylabel('Amplitude')
plt.show()

print(f"Durée du fichier : {len(y)/sr:.2f} secondes")
print(f"Taux d'échantillonnage : {sr} Hz")
print(f"Amplitude moyenne (RMS) : {np.mean(np.abs(y)):.4f}")