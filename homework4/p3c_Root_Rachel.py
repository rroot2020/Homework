import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from PIL import Image

def convert_bw(pic):

    bw = pic.copy()

    rows = len(pic)

    cols = len(pic[0])

    for r in range(rows):
        for c in range(cols):
            
            total = int(pic[r][c][0]) + int(pic[r][c][1]) + int(pic[r][c][2])

            gray = total // 3
            bw[r][c][0] = gray
            bw[r][c][1] = gray
            bw[r][c][2] = gray

    return bw

def image_gen(file_name, steps):

    pic1 = np.array(Image.open(file_name).convert("RGB"), dtype=np.uint8)
    
    pic2 = convert_bw(pic1)

    for i in range(steps):

        w = i / (steps - 1)

        mix = (1 - w) * pic1 + w * pic2

        yield mix.astype(np.uint8)

fig = plt.figure(figsize=(8, 4.8))

plt.axis("off")
plt.subplots_adjust(left=0, right=1, top=1, bottom=0)

pics = []

for pic in image_gen("homework4/Grand_Teton-800-480.jpg", 10):

    frame = plt.imshow(pic, animated=True)

    pics.append([frame])

ani = animation.ArtistAnimation(fig, pics, interval=200, blit=True)

ani.save("homework4/animated.gif", writer="pillow")

plt.show()
