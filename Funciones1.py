import numpy as np
from scipy.io import wavfile

def convertir_estereo_a_mono(archivo_entrada, archivo_salida):
    # 1. Leer el archivo WAV
    # sample_rate es la frecuencia de muestreo (ej. 44100 Hz)
    # data es un array de numpy con los datos del audio
    sample_rate, data = wavfile.read(archivo_entrada)

    # 2. Verificar si el audio es estéreo
    # Si es estéreo, la forma (shape) de 'data' será (num_muestras, 2)
    if len(data.shape) == 2 and data.shape[1] == 2:
        
        # 3. Promediar los dos canales para convertir a mono.
        # axis=1 significa que promediamos a lo largo de las columnas (canales)
        # .astype(data.dtype) es MUY importante para mantener el formato original (ej. int16)
        # y evitar que el audio suene con ruido o distorsión.
        data_mono = data.mean(axis=1).astype(data.dtype)
        
        # 4. Guardar el nuevo archivo WAV
        wavfile.write(archivo_salida, sample_rate, data_mono)
        print(f"Éxito: El archivo se ha convertido a mono y guardado como '{archivo_salida}'")
        
    elif len(data.shape) == 1:
        print("El archivo de entrada ya es mono.")
    else:
        print("El archivo tiene un formato no soportado (más de 2 canales).")

# Ejemplo de uso:
convertir_estereo_a_mono('trumpet-hit-bright-shot.wav', 'audio_mono.wav')

def calcular_valor_medio(x):
    """
    Calcula el valor medio (promedio, μ) de un vector de entrada.
    
    Parámetros:
    x (array_like): Vector de entrada (puede ser lista o numpy array).
    
    Retorna:
    float: El valor medio de los elementos del vector.
    """
    x = np.array(x) # Aseguramos que sea un arreglo de numpy
    N = len(x)
    
    # Formula: (1/N) * sumatoria(x[n])
    mu = np.sum(x) / N
    return mu


def calcular_desvio_estandar(x):
    """
    Calcula el desvío estándar muestral (σ) de un vector de entrada.
    Utiliza la función calcular_valor_medio() internamente.
    
    Parámetros:
    x (array_like): Vector de entrada numérico.
    
    Retorna:
    float: El desvío estándar de la señal.
    """
    x = np.array(x)
    N = len(x)
    
    # Calculamos 'mu' reutilizando la función anterior, como sugiere el enunciado
    mu = calcular_valor_medio(x)
    
    # Formula: raiz_cuadrada( (1 / (N-1)) * sumatoria( |x[n] - mu|^2 ) )
    # Nota: np.abs() obtiene el valor absoluto
    diferencias_al_cuadrado = np.abs(x - mu)**2
    sumatoria = np.sum(diferencias_al_cuadrado)
    
    sigma = np.sqrt(sumatoria / (N - 1))
    return sigma


def calcular_rms(x):
    """
    Calcula el valor RMS (Root Mean Square - Raíz Cuadrada Media) 
    de un vector de entrada.
    
    Parámetros:
    x (array_like): Vector de entrada numérico.
    
    Retorna:
    float: El valor RMS de la señal.
    """
    x = np.array(x)
    N = len(x)
    
    # Formula: raiz_cuadrada( (1 / N) * sumatoria( |x[n]|^2 ) )
    cuadrados = np.abs(x)**2
    sumatoria = np.sum(cuadrados)
    
    rms = np.sqrt(sumatoria / N)
                  

    return rms

    # Creamos un vector de prueba
if __name__ == "__main__":
    vector_prueba = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
    
    print(f"Vector de entrada: {vector_prueba}")
    print(f"Valor Medio MAMADON (μ):   {calcular_valor_medio(vector_prueba):.4f}")
    print(f"Desvío Estándar (σ): {calcular_desvio_estandar(vector_prueba):.4f}")
    print(f"Valor RMS (rms):   {calcular_rms(vector_prueba):.4f}")
    