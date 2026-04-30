import random

def adivinar_numero(usuario_num):
    num = random.randint(1, 10)
    
    if usuario_num == num:
        resultado = f"awebo le atinaste my rei{num}"
        color = "par"
        acierto = True
    else:
        resultado = f"Baboso! El número era {num}, no {usuario_num}"
        color = "impar"
        acierto = False
    
    return resultado, color, acierto