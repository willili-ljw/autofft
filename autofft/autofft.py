import numpy as np
import matplotlib.pyplot as plt
import matplotlib

class autofft():
    
    def __init__(self, path):
        self.path = path
        with np.load(self.path) as loading:
            self.data = loading['data']
            self.freq = loading['sampled_at']

    def plot(self, signal=True, spectra=True):
        data = self.data.copy()
        freq = self.freq
        if signal:
            plt.plot(data)
            plt.show()
            
        f = np.fft.fft(data)
        f_x = np.fft.fftfreq(len(data), d=1/freq)
        
        f = np.fft.fftshift(f)
        f_x = np.fft.fftshift(f_x)
        
        if spectra:
            plt.plot(f_x, np.abs(f))
            plt.show()

    def fft(self):
        data = self.data.copy()
        freq = self.freq
        x = np.fft.fftfreq(len(data), d=1/freq)
        y = np.fft.fft(data)

        y = np.fft.fftshift(y)
        x = np.fft.fftshift(x)
        
        return  x, y