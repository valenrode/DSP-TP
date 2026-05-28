import numpy as np
from matplotlib import pyplot as plt
from scipy.fft import fft, ifft, fftfreq

def plot_array(np_array,sample_rate,titulo,name_x,name_y):

    """
 Plots a vectorized signal.

    Parameters:
        np_array (numpy.ndarray): The signal vector to plot.
        sample_rate (int): The sampling rate.
        title (str): The title of the plot (in quotes).
        name_x (str): The name of the X-axis (in quotes).
        name_y (str): The name of the Y-axis (in quotes).

    Example of use:

        >>> signal = np.array([1, 2, 3, 4, 5])
        >>> plot_array(signal, 44100, "My signal", "Time (s)", "Amplitude")

    Displays a plot with the signal "signal" on the Y-axis and time on the X-axis.
    """
    duracion=(len(np_array)//sample_rate)
    t=np.linspace(0,duracion,len(np_array))
    plt.plot(t,np_array)
    plt.xlim((0,duracion))
    plt.xlabel(name_x)
    plt.ylabel(name_y)
    plt.title(titulo)
    plt.show()
    


def dft(signal, sample_rate):
    """
    Calcula la FFT de una señal.
    
    Parámetros:
    - signal: array de NumPy con los datos de la señal.
    - sample_rate: frecuencia de muestreo en Hz (cuántos datos se toman por segundo).
    """
    n = len(signal)
    
    # 1. Calcular la FFT y las frecuencias correspondientes
    fft_values = np.fft.fft(signal)
    freq= np.fft.fftfreq(n, d=1/sample_rate)

    # 2. Tomar solo la mitad positiva (la FFT es simétrica , por ser real)
    half_n = n // 2
    frequencies_positive = freq[:half_n]
    
    # Calculamos la magnitud y la normalizamos según el número de muestras
    magnitud = np.abs(fft_values[:half_n]) * 2 / n

    return magnitud,frequencies_positive

def plotdft(magnitud,freq,titulo):
    plt.figure(figsize=(10, 5))
    plt.plot(freq, magnitud, color='crimson', linewidth=1.5)
    plt.title(titulo)
    plt.xlabel('Frecuencia (Hz)')
    plt.ylabel('Magnitud / Amplitud')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.show()
    

def rta_frecuencia(y,x):
    h=y/x
    return h
# ==========================================
# EJEMPLO DE USO
# ==========================================
if __name__ == "__main__":
    # Configuración de la señal de prueba
    fs = 1000          # Frecuencia de muestreo: 1000 Hz (1000 puntos por segundo)
    duration = 2.0     # Duración: 2 segundos
    t = np.linspace(0, duration, int(fs * duration), endpoint=False)
    
    # Creamos una señal con dos frecuencias: 50 Hz y 120 Hz, más algo de ruido
    f1, f2 = 50, 120
    senal1 = 3.0 * np.sin(2 * np.pi * f1 * t) + 1.5 * np.sin(2 * np.pi * f2 * t)
    #Defino el impulso unitario para simplificar cálculos
    impulso = np.zeros(int(fs*duration))
    impulso[0] = int(fs*duration) / 2 
    # Graficar la señal original en el tiempo (opcional, para comparar)
    plt.figure(figsize=(10, 3))
    plt.plot(t[:200], senal1[:200]) # Solo mostramos los primeros 200 puntos
    plt.plot(t[:10], impulso[:10])
    plt.title("Señal original en el dominio del tiempo (fragmento)")
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Amplitud")
    plt.grid(True)
    plt.show()
    
    #¡Llamamos a nuestra función de FFT!
    modulo1,freqs1=dft(senal1, sample_rate=fs)
    modulo2,freqs2=dft(impulso, sample_rate=fs)
    plotdft(modulo1,freqs1,"Modulo de la DFT 1")
    plotdft(modulo2,freqs2,"Modulo de la DFT 2")

    h=rta_frecuencia(modulo1,modulo2)
    plotdft(h,freqs2,"RTA en frecuencia")