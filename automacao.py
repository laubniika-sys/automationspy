import pyautogui as pa
import time
import pyperclip
pa.PAUSE = 1

pa.press('win')

pa.write('firefox')

pa.press('enter')
time.sleep(3)

pa.write('youtube.com')
time.sleep(2)

pa.press('enter')
time.sleep(5)

pa.click(x=781, y=147)
time.sleep(3)

pa.write('berserk soundtrack')
pa.press('enter')

time.sleep(4)

pa.click(x=744, y=350)


