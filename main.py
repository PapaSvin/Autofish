import cv2
import numpy as np
import pyautogui
import time
import keyboard
import threading

# Загрузите изображения объектов
object1 = cv2.imread('Obj.png')
object2 = cv2.imread('object2.png')

# Функция для нажатия клавиши "пробел" с заданным интервалом
def press_space():
    keyboard.press('space')
    time.sleep(0.4)
    keyboard.release('space')

# Функция для объекта 1
def object1_logic(object1_found):
    space_pressed = False
    while True:
        screenshot = pyautogui.screenshot()
        screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

        result1 = cv2.matchTemplate(screenshot, object1, cv2.TM_CCOEFF_NORMED)
        threshold = 0.8
        locations1 = np.where(result1 >= threshold)
        locations1 = list(zip(*locations1[::-1]))

        if len(locations1) != 0:
            object1_found = True
            space_pressed = False
            print('1')  # Видно объект
        else:
            object1_found = False
            if not space_pressed:
                press_space()
                space_pressed = True
            print('0')  # Объект не видно

        if cv2.waitKey(1) == 27:
            break

# Функция для объекта 2
def object2_logic(object2_found):
    space_pressed = False
    while True:
        screenshot = pyautogui.screenshot()
        screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

        result2 = cv2.matchTemplate(screenshot, object2, cv2.TM_CCOEFF_NORMED)
        threshold = 0.5
        locations2 = np.where(result2 >= threshold)
        locations2 = list(zip(*locations2[::-1]))

        if len(locations2) != 0:
            object2_found = True
            space_pressed = False
            print('2')  # Видно объект
            time.sleep(1)  # Увеличьте временную задержку перед выполнением действий
            keyboard.press('enter')
            time.sleep(0.4)
            keyboard.release('enter')
            time.sleep(5)
            keyboard.press('alt')
            time.sleep(0.4)
            keyboard.release('alt')
            time.sleep(1)  # Увеличьте временную задержку после выполнения действий
        else:
            object2_found = False
            if not space_pressed:
                press_space()
                space_pressed = True
            print('0')  # Объект не видно

        if cv2.waitKey(1) == 27:
            break

if __name__ == "__main__":
    object1_found = False
    object2_found = False

    thread1 = threading.Thread(target=object1_logic, args=(object1_found,))
    thread2 = threading.Thread(target=object2_logic, args=(object2_found,))

    thread1.start()
    thread2.start()

    thread1.join()
    thread2.join()

