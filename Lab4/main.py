import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from scipy.ndimage import convolve

# --- Завдання 1: Оператор Кірша (4 головні напрямки) ---

def kirsch_filter_4_directions(image_array):
    """
    Реалізація оператора Кірша для 4 напрямків: Пн, Сх, Пд, Зх.
    """
    # Визначаємо ядра для 4-х напрямків згідно з теорією
    kernels = {
        'North': np.array([[ 5,  5,  5], [-3,  0, -3], [-3, -3, -3]]),
        'East':  np.array([[-3, -3,  5], [-3,  0,  5], [-3, -3,  5]]),
        'South': np.array([[-3, -3, -3], [-3,  0, -3], [ 5,  5,  5]]),
        'West':  np.array([[ 5, -3, -3], [ 5,  0, -3], [ 5, -3, -3]])
    }
    
    # Обчислюємо згортку для кожного напрямку
    img_float = image_array.astype(float)
    results = [convolve(img_float, k) for k in kernels.values()]
    
    # Фінальний результат — це максимум серед усіх напрямків для кожного пікселя
    max_gradient = np.max(results, axis=0)
    
    # Нормалізуємо результат у діапазон [0, 255]
    return np.clip(max_gradient, 0, 255).astype(np.uint8)

# --- Завдання 2: Соляризація ---

def solarization_effect(image_array):
    """
    Математична модель соляризації: g = k * f * (f_max - f)
    """
    f = image_array.astype(float)
    f_max = 255.0
    # Коефіцієнт k = 4 / f_max для того, щоб результат не перевищував 255
    k = 4.0 / f_max
    
    # Обчислюємо параболічне перетворення
    g = k * f * (f_max - f)
    
    return np.clip(g, 0, 255).astype(np.uint8)

# --- Основна частина програми ---

# 1. Завантаження зображення та підготовка
img_original = Image.open("image.jpg").convert("L")
img_np = np.array(img_original)

# 2. Виконання завдань
res_kirsch = kirsch_filter_4_directions(img_np)
res_solar = solarization_effect(img_np)

# 3. Візуалізація результатів та гістограм
titles = ['Оригінал', 'Оператор Кірша (4 напр.)', 'Соляризація']
images = [img_original, Image.fromarray(res_kirsch), Image.fromarray(res_solar)]

plt.figure(figsize=(15, 10))

for i in range(3):
    # Відображення зображень
    plt.subplot(2, 3, i + 1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')
    
    # Побудова гістограм
    plt.subplot(2, 3, i + 4)
    plt.bar(range(256), images[i].histogram(), color='gray', width=1)
    plt.title(f"Гістограма: {titles[i]}")
    plt.xlabel("Яскравість")
    plt.ylabel("Кількість пікселів")

plt.tight_layout()
plt.show()