import os
from PIL import Image
import numpy as np

files = os.listdir("data/archive/PetImages/Cat")
image = Image.open("data/archive/PetImages/Cat/10000.jpg")
#print(files[:5])
print(image)
#image.show()
pixels = np.array(image)

print(pixels.shape)
print(pixels[0, 0])

PIXELS_WIDTH = 360
PIXELS_HEIGHT = 431

def pixel_brightness(x: int, y: int) -> float:
    total=0
    mean=0

    for num in pixels[x,y]:
        total += int(num)
    mean = total/3
    return mean

def average_image_brightness()-> float:
    av_im_br = 0
    for x in range(PIXELS_WIDTH):
        for y in range(PIXELS_HEIGHT):
            av_im_br += pixel_brightness(x,y)
    return av_im_br

print(average_image_brightness())





