def validacion(sentido: bool, dato: int):
    if sentido: # HORIZONTAL
        if dato >= 0 and dato <= 24000: return "dir2"
        elif dato >= 36000 and dato <= 65535: return "dir1"
        else: return "center"
    else: # VERTICAL
        if dato >= 0 and dato <= 24000: return "dir1"
        elif dato >= 36000 and dato <= 65535: return "dir2"
        else: return "center"