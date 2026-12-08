import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

def convert_bw(img):

    new_img = img.copy()

    height = len(img)

    width = len(img[0])

    for y in range(height):

        for x in range(width):

            red = int(img[y][x][0])
            green = int(img[y][x][1])
            blue = int(img[y][x][2])
            
            avg = (red + green + blue) // 3
            
            new_img[y][x][0] = avg
            new_img[y][x][1] = avg
            new_img[y][x][2] = avg

    return new_img

def image_gen(file_name, steps):

    img1 = np.array(Image.open(file_name).convert("RGB"), dtype=np.uint8)
    img2 = convert_bw(img1)

    for a in np.linspace(0, 1, steps):

        res = (1 - a) * img1 + a * img2
        yield res.astype(np.uint8)

count = 0

for frame in image_gen("homework4/Grand_Teton-800-480.jpg", 5):

    plt.imsave("homework4/step_" + str(count) + ".jpg", frame)

    count = count + 1
