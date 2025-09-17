# pip install pillow
from PIL import Image, ImageFilter



# 打开一个png图片

img = Image.open('./girl.png')
w,h = img.size

print(f'图像原始尺寸: {w},{h}')

# 缩放50%
newSize = (w//2, h//2)
img.thumbnail(newSize)
print(f'缩放50%后的尺寸:{newSize[0]},{newSize[1]}')
img.save('./girl_thumbnail.png')
img.close()

# 打开一个新的图像文件
img2 = Image.open('./girl_thumbnail.png')
img2 = img2.filter(ImageFilter.BLUR)
img2.save('girl_blur.png')
img2.close()