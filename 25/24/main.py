mail = """Hei,

Jeg måtte dra raskt og glemte si ifra. Men jeg gleder meg å komme hjem igjen og pynte juletreet. Spesielt skal det bli godt å få opp juletrekulene; de minner meg slik om nesa til Rudolf. Men først må rubbel og bit av disse gavene leveres til barn over hele kloden.

Julekos,
Nissen over alle Nisser"""

text = "Jeg måtte dra raskt og glemte si ifra. Men jeg gleder meg å komme hjem igjen og pynte juletreet. Spesielt skal det bli godt å få opp juletrekulene; de minner meg slik om nesa til Rudolf. Men først må rubbel og bit av disse gavene leveres til barn over hele kloden."

print(len(text))

from PIL import Image

# Åpne bildet
img = Image.open("juletreet.png")  # bytt til riktig filnavn
pixels = img.load()

# Liste med koordinater (x, y)
coordinates = [
    (69, 906),
    (274, 900),
    (671, 812),
    (486, 586),
    (215, 458),
    (395, 339),
    (283, 553),
    (562, 292),
]

# Les og skriv ut fargekoder
for i, (x, y) in enumerate(coordinates, start=1):
    rgb = pixels[x, y]
    # print(f"{i}: Piksel ({x}, {y}) -> RGB: {rgb}")
    print(text[rgb[0]])