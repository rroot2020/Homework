from p4a_Root_Rachel import img_miniature
from image_blur import image_load, image_save, fmt_save_filename

def main():
    file_name = "homework4/florida-keys-800-480.jpg"

    pic = image_load(file_name)

   
    new_pic = img_miniature(pic)

    new_name = fmt_save_filename(file_name, "mini")

    image_save(new_name, new_pic)

    print("Mini Pic:", new_name)


main()