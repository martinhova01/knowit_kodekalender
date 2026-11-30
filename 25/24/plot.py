from PIL import Image
import matplotlib.pyplot as plt

# Last bildet
img = Image.open("juletreet.png")  # bytt filnavn ved behov

# Koordinatene dine (x, y)
points = [
    (69, 906),
    (274, 900),
    (671, 812),
    (486, 586),
    (675, 478),
    (215, 458),
    (395, 339),
    (562, 292),
]

# Del opp i x- og y-lister
xs = [p[0] for p in points]
ys = [p[1] for p in points]

# Plot
plt.imshow(img)
plt.scatter(xs, ys, s=100, marker='o')  # s = størrelse
plt.title("Piksler brukt i meldingen")
plt.axis("off")

plt.show()