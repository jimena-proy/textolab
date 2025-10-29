from textolab.espejo import invertir_texto
from textolab.vocales import contar_vocales
texto="python"
print("Texto: ", texto)
print("Texto invertido: ", invertir_texto(texto))
print("Cantidad de vocales: ", contar_vocales(texto))