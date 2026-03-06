import pyautogui as pag
import time

#Passo 0: Abrir o site

pag.press('win')
pag.write('firefox')
pag.press('enter')
time.sleep(1)
pag.write('https://humanbenchmark.com/tests/aim')
pag.press('enter')
time.sleep(2)

#Passo 1: Iniciar o jogo

pag.click(x=958, y=402)

#Passo 2: Estabelecer a área do jogo

#Point(x=430, y=137) superior esquerdo
#Point(x=1488, y=667) inferior direito
left = 430
top = 137
width = 1488 - left
height = 667 - top

#Passo 3: Jogar o jogo

for i in range(30): # Jogo tem 30 alvos
    while True:
        foto = pag.screenshot(region=(left, top, width, height))
        image = pag.locate('alvoaimtest.png', foto, confidence=0.7)
        if image is not None:
            center = pag.center(image)
            pag.click(center.x + left, center.y + top)
            break
