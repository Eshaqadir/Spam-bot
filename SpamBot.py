import pyautogui
import time
import datetime

time.sleep(2)

while True:
    print(datetime.datetime.now())
    pyautogui.typewrite("Reminder: Submit your final deliverables for project!")
    pyautogui.press("enter")
    time.sleep(31)

    print(datetime.datetime.now())
    pyautogui.typewrite("Reminder: Do your quizes due tomorrow!")
    pyautogui.press("enter")
    time.sleep(31)

    print(datetime.datetime.now())
    pyautogui.typewrite("Reminder: Take the dog out for a walk!")
    pyautogui.press("enter")
    time.sleep(31)