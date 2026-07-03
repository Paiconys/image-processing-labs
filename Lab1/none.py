import os

# Список файлів, які ми створили в Task 1
files = [
    "Task 1/1_bit.bmp", "Task 1/1_bit.tiff",
    "Task 1/8_bit.bmp", "Task 1/8_bit.tiff",
    "Task 1/24_bit.bmp", "Task 1/24_bit.tiff"
]

print("\n--- Дані для Таблиці 1.2 ---")
print(f"{'Файл':<20} | {'Розмір (КБ)':<12}")
print("-" * 35)

for file_path in files:
    if os.path.exists(file_path):
        # Отримуємо розмір у байтах та переводимо у КБ
        size_bytes = os.path.getsize(file_path)
        size_kb = size_bytes / 1024
        print(f"{os.path.basename(file_path):<20} | {size_kb:>10.2f} KB")
    else:
        print(f"{file_path:<20} | Не знайдено")