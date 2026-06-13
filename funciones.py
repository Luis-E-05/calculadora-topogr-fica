import math

def decimal_a_gms(grados_decimales):
    grados_enteros = int(grados_decimales)
    resto_minutos = abs(grados_decimales - grados_enteros) * 60
    minutos = int(resto_minutos)
    segundos = (resto_minutos - minutos) * 60
    return grados_enteros, minutos, round(segundos, 2)

def trPolRe(x, D):
    Rad = math.radians(x)
    Est = math.sin(Rad) * D
    Nor = math.cos(Rad) * D
    return Nor, Est

def trRecPl(N, E):
    
    dgr = math.atan2(E, N)
    rad = math.degrees(dgr)
    
    if rad < 0:
        rad += 360
        
    g, m, s = decimal_a_gms(rad)
    dis = math.sqrt((N**2) + (E**2))
    
    return f"{g}° {m}' {s}\"", dis