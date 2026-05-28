#Recibe 2 señales distintas, en fila 1 los valores de amplitud y en la fila 2 los valores de n respectivos para cada valor de amplitud
#signal 1: vector np de n cantidad de columnas y 2 filas , la primera con valores de amplitud y la segunda con valores de n
import numpy as np
import scipy as sp
def convolve_lineal(signal1,signal2):
    nxi=signal1[1][0]
    nhi=signal2[1][0]
    nxd=signal1[1][-1]
    nhd=signal2[1][-1]
    nyi=nxi-nhi
    nyd=nxd+nhd
    print(f"El largo de la convolucion es desde {nyi} hasta {nyd}")
    convolucion=np.convolve(signal1[0],signal2[0])
    print(f"Y la misma vale {convolucion}")


def circular_convolve(signal, kernel):
    # Perform FFT on both signals
    signal_fft = np.fft.fft(signal)
    kernel_fft = np.fft.fft(kernel)
    
    # Multiply in frequency domain and perform Inverse FFT
    result = np.fft.ifft(signal_fft * kernel_fft)
    
    # Return the real part
    
    print(f"La convolucion circular vale{np.real(result)}")
    return np.real(result)


if __name__ == "__main__":
    signal1=[[0,1,3,2,4,0,0,0,0],[-1,0,1,2,3,4,5,6,7]]
    signal2=[[2,1,3,2,5,0,0,0,0],[0,1,2,3,4,5,6,7,8]]
    
    convolve_lineal(signal1,signal2)
    circular_convolve(signal1[0],signal2[0])
