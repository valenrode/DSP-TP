import Funciones1

vector_prueba = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
print(f"Vector de entrada: {vector_prueba}")
print(f"Valor Medio (μ):   {Funciones1.calcular_valor_medio(vector_prueba):.4f}")
print(f"Desvío Estándar (σ): {Funciones1.calcular_desvio_estandar(vector_prueba):.4f}")
print(f"Valor RMS (rms):   {Funciones1.calcular_rms(vector_prueba):.4f}")