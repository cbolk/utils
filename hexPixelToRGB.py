DIM = 6
def hexPixelToRGB(hexStr):
    rgb = []
    i = 0
    while i < DIM:
        # take two hexadecimal characters
        hexComp = hexStr[i] + hexStr[i + 1]
        # convert from hexadecimal to integer
        value = int(hexComp, 16)
        rgb.append(value)
        i += 2
    return rgb
