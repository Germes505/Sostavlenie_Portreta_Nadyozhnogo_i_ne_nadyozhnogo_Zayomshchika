import os
import kagglehub

# Устанавливаем токен (скопируй свой полный токен)
os.environ['KAGGLE_API_TOKEN'] = # Вставить свой токен

# Скачиваем данные соревнования Home Credit
path = kagglehub.competition_download('home-credit-default-risk')

print(f"Данные скачаны в: {path}")


import zipfile
import os

# Находим zip файл в папке
for file in os.listdir(path):
    if file.endswith('.zip'):
        zip_path = os.path.join(path, file)
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(path)
        print(f"Распакован: {file}")
        # os.remove(zip_path)  # Удаляем архив после распаковки

# Смотрим, какие файлы есть
print("\nФайлы в папке:")
for file in os.listdir(path):
    print(f"  - {file}")