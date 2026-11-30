from PIL import Image

img = Image.open("juletreet.png").convert("RGB")
width, height = img.size
pixels = img.load()

def iter_pixels_bottom_to_top_left_to_right():
    for y in range(height - 1, -1, -1):   # bunn → topp
        for x in range(width):            # venstre → høyre
            yield x, y, pixels[x, y]    
            
message = []

for x, y, (r, g, b) in iter_pixels_bottom_to_top_left_to_right():
    if 32 <= b <= 126:          # printable ASCII
        message.append(chr(b))

# print("".join(message))


bits = []

for x, y, (r, g, b) in iter_pixels_bottom_to_top_left_to_right():
    bits.append(str(b & 1))

# grupper i bytes
chars = []
for i in range(0, len(bits) - 7, 8):
    byte = bits[i:i+8]
    value = int("".join(byte), 2)
    if 32 <= value <= 126:
        chars.append(chr(value))
    else:
        chars.append(".")

# print("".join(chars))

def is_red_ball(r, g, b):
    return r > 150 and g < 140 and b < 140

bits = []

for x, y, (r, g, b) in iter_pixels_bottom_to_top_left_to_right():
    if is_red_ball(r, g, b):
        bits.append(str(b & 1))

chars = []
for i in range(0, len(bits) - 7, 8):
    value = int("".join(bits[i:i+8]), 2)
    if 32 <= value <= 126:
        chars.append(chr(value))

print("".join(chars))