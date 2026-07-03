from PIL import Image
import numpy as np

sourece_image = "76561198801864436.jpg"

#task 1

img = Image.open(sourece_image)


#Коныертація і збереженя
img.convert('1').save("Task 1/1_bit.bmp") 
img.convert('L').save("Task 1/8_bit.bmp") 
img.convert('RGB').save("Task 1/24_bit.bmp") 
            
img.convert('1').save("Task 1/1_bit.tiff") 
img.convert('L').save("Task 1/8_bit.tiff") 
img.convert('RGB').save("Task 1/24_bit.tiff")       
    
#task 2

print("Image format:", img.format)
print("Image size:", img.size)
print("Image mode:", img.mode)


# Отримуємо пікселі
pixels = list(img.getdata())

# Рахуємо унікальні кольори
unique_colors = set(pixels)
colors_count = len(unique_colors)

print(f"🌈 Кількість кольорів: {colors_count}")
print(f"   Всього пікселів: {len(pixels)}")



data = np.array(img)
h, w = data.shape[:2]

# 2. Красно-білий ефект (через маску яскравості)
mask = data.mean(axis=2) > 128
data[mask], data[~mask] = [255, 255, 255], [255, 0, 0]

# 3. Зелена смуга: рівно нижня половина (від h/2 до кінця h)
data[h // 2 :, :] = [0, 255, 0]

# 4. Збереження
Image.fromarray(data).save('output.jpg')