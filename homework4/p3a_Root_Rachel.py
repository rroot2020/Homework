import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

def convert_bw(img):

    new_pic = img.copy()

    avg = np.mean(img, axis=2).astype(np.uint8)

    new_pic[:] = avg[:, :, np.newaxis]

    return new_pic


pic = np.array(Image.open("homework4/Grand_Teton-800-480.jpg").convert("RGB"), dtype=np.uint8)

bw_pic = convert_bw(pic)

plt.imsave("homework4/bw_Grand_Teton.jpg", bw_pic)

plt.imshow(bw_pic)

plt.show()