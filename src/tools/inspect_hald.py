from image_reader import read_image

image = read_image("../input/HALD_64.png")

pixels = image.reshape(-1,3)

tests = [
    0,
    63,
    64,
    127,
    128,
    511,
    512,
    513,
    4095,
    4096,
    8191,
    8192,
    16383,
    16384,
]

print()

for i in tests:
    print(i, pixels[i])