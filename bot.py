import pyautogui as pag
import time


mesaj = input("yazılacak kelimeyi giriniz : ")

time.sleep(5)
a = 1
while a<1000:
    a+=1
    pag.write(mesaj)
    pag.press("Enter")
