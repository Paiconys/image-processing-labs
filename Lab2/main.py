import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# --- Завдання 1: Функція перетворення ---

def gamma_correction(img, gamma):
    # Коффициент c для нормировки в диапазон 0-255
    c = 255 / (255**gamma)
    # Создаем таблицу перекодировки (LUT)
    lut = [np.clip(c * (i**gamma), 0, 255) for i in range(256)]
    return img.point(lut)

def binarization(img, threshold):
    # Простая ступенчатая функция (Вариант 11)
    return img.point(lambda p: 255 if p >= threshold else 0)

# --- Подготовка данных ---

# Загружаем фото и переводим в оттенки серого
img_original = Image.open("image.jpg").convert("L")

# Создаем искусственно затемненное и осветленное фото для демонстрации (как в ЛР)
img_dark = img_original.point(lambda p: p * 0.4)
img_light = img_original.point(lambda p: min(255, p * 1.6))

# --- Визуализация Гамма-коррекции ---

images = [img_original, img_dark, img_light]
# Подбираем гамму: для темного < 1 (осветляем), для светлого > 1 (затемняем)
gammas = [1.0, 0.5, 2.0] 
titles = ["Original", "Dark (Target)", "Light (Target)"]

plt.figure(figsize=(12, 8))
for i in range(3):
    # Исходное + Гистограмма
    plt.subplot(3, 3, i + 1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    
    plt.subplot(3, 3, i + 4)
    plt.bar(range(256), images[i].histogram(), color='gray', width=1)
    
    # Результат коррекції
    corrected = gamma_correction(images[i], gammas[i])
    plt.subplot(3, 3, i + 7)
    plt.imshow(corrected, cmap='gray')
    plt.title(f"Gamma = {gammas[i]}")

plt.tight_layout()
plt.show()

# --- Візуализация Бінаризації ---

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.imshow(img_original, cmap='gray')
plt.title("Grayscale")

plt.subplot(1, 2, 2)
binary = binarization(img_original, 128) # Порог 128
plt.imshow(binary, cmap='gray')
plt.title("Binarized (Threshold 128)")

plt.show()