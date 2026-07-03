import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter, maximum_filter, minimum_filter

def arithmetic_mean_filter(image_array, size):
    """
    Фільтр середнього арифметичного.
    Обчислює середнє значення всіх пікселів у вікні[cite: 60, 61].
    """
    return uniform_filter(image_array, size=size)

def midpoint_filter(image_array, size):
    """
    Фільтр середньої точки.
    Знаходить (max + min) / 2 серед пікселів оточення.
    """
    max_f = maximum_filter(image_array, size=size)
    min_f = minimum_filter(image_array, size=size)
    return ((max_f.astype(np.float32) + min_f.astype(np.float32)) / 2).astype(np.uint8)

# 1. Завантаження зображення
img = Image.open("image.jpg").convert("L")
img_np = np.array(img)

# Додамо трохи шуму для демонстрації роботи фільтрів
noise = np.random.normal(0, 25, img_np.shape).astype(np.int16)
img_noisy = np.clip(img_np.astype(np.int16) + noise, 0, 255).astype(np.uint8)

# 2. Застосування фільтрів (розмір маски можна змінювати)
mask_size = 5 # Завдання вимагає вибір розміру [cite: 128]
res_mean = arithmetic_mean_filter(img_noisy, mask_size)
res_midpoint = midpoint_filter(img_noisy, mask_size)

# 3. Візуалізація
titles = ['Зашумлене зображення', 'Середнє арифметичне', 'Середня точка']
results = [img_noisy, res_mean, res_midpoint]

plt.figure(figsize=(15, 10))
for i in range(3):
    plt.subplot(2, 3, i+1)
    plt.imshow(results[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')
    
    plt.subplot(2, 3, i+4)
    plt.bar(range(256), Image.fromarray(results[i]).histogram(), color='gray', width=1)
    plt.title(f"Гістограма {i+1}")

plt.tight_layout()
plt.show()