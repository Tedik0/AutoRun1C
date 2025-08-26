import json
import os
import subprocess
import csv
import io
import time
import pyautogui  # для нажатия клавиш
import keyboard
import re

# --- Читаем конфиг ---
with open('info.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# --- Запуск 1С ---
def start():
    os.startfile(data["link"])
    print("Запуск 1С...")
    time.sleep(3)

    statys(data['prilog'])


# --- Получение заголовка окна по имени процесса ---
def statys(url):
    # находим процесс / подпроцесс
    result = subprocess.run(
        ["tasklist", "/FI", f"IMAGENAME eq {url}", "/v", "/FO", "csv"],
        capture_output=True,
        text=True,
        encoding="cp866"  # правильная кодировка для tasklist в русской консоли
    )
    # выводим с кодировкой utf 8
    output = result.stdout

    data = output
    # Создаем объект для чтения CSV из строки
    reader = csv.reader(io.StringIO(data), delimiter=',', quotechar='"')

    # Превращаем в список




    # делим 2 списка, нам нужен только один и последний элемент
    rows = list(reader)

    header = rows[0]  # первая строка — шапка
    values = rows[1:]  # остальные строки — данные

    print(values[-1])  # последний элемент из данных

    #return values[-1]



# --- Действия ---
def press_enter():
    print("Нажимаем Enter...")
    pyautogui.press('enter')

def press_escape_and_enter():
    print("Нажимаем Esc и Enter...")
    pyautogui.press('esc')
    time.sleep(1)
    pyautogui.press('enter')

def kassir():
    print("Выполняем авторизацию кассира...")
    pyautogui.press('f4')  # меню выбора
    time.sleep(1)
    pyautogui.press('tab')  # табаемся на поиск
    time.sleep(1)
    keyboard.write(f'{data["name"]}')  # Пишем имя
    time.sleep(10)
    press_enter()  # подтверждаем
    time.sleep(1)
    press_enter()  # ещё подтверждаем
    time.sleep(1)
    pyautogui.press('tab')  # табаемся на поле с паролем
    time.sleep(1)
    pyautogui.press('1')
    time.sleep(1)
    press_enter()

start()