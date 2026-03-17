import numpy as np

def gaussian(x, mu=0, sig=1, amp=1):
    return amp*np.exp(-1*((x-mu)**2)/(2*sig**2))