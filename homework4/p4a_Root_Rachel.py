
import numpy as np
from image_blur import image_load, image_save, img_blur, fmt_save_filename
#assuming there is no specific picture we have to use. 

def img_miniature(img):
    #new pic specs
    blur_img = img.copy()

    hght = img.shape[0]

    part = hght // 3

    blur_img[:part] = img_blur(img[:part], np.ones((10, 10))) #didnt give specific blur ratios on hw
    
    blur_img[part:part * 2] = img_blur(
       
       img[part:part * 2], np.ones((4, 4))
    )


    blur_img[part * 2:] = img_blur(

        img[part * 2:], np.ones((2, 2))

    )

    return blur_img


def main():
     file_name = "homework4/florida-keys-800-480.jpg"

     pic = image_load(file_name)

     new_pic = img_miniature(pic)

     new_name = fmt_save_filename(file_name, "mini")

     image_save(new_name, new_pic)

     print("Mini Pic:", new_name)


if __name__ == "__main__":

    main()
