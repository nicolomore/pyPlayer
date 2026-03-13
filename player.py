from GUI import *
import os
import sys

pygame.init()
DIMENSIONI = (500, 700)
schermo = pygame.display.set_mode(DIMENSIONI)

def prossima():
    global indice
    if indice == len(canzoni) - 1:
        indice = 0
    else:
        indice += 1
    musica(True)

def precedente():
    global indice
    if indice == 0:
        indice = len(canzoni) - 1
    else:
        indice -= 1
    musica(True)

def musica(change : bool = False):
    global indice
    global riproduzione
    if change:
        if(riproduzione == 0 or riproduzione == 2 or riproduzione is None):
            startBtn.iconnumber = 1
        riproduzione = None
    if riproduzione is None:
        if isinstance(canzoni, list):
            pygame.mixer.music.load(miaCartella + "/audio/" + canzoni[indice])
            titolo.setText(canzoni[indice].removesuffix(".mp3"))
        else:
            pygame.mixer.music.load(canzoni)
            titolo.setText(nome)
        pygame.mixer.music.play()
        riproduzione = True
    elif riproduzione:
        pygame.mixer.music.pause()
        riproduzione = False
    else:
        pygame.mixer.music.unpause()
        riproduzione = True

indice = 0
scala = 0.5
miaCartella = os.path.dirname(os.path.abspath(__file__))
print(miaCartella)
riproduzione = None
foto = Image((((DIMENSIONI[0] - Image(None ,miaCartella + "/immagini/logo.jpeg", scala).surface.get_width()) / 2, DIMENSIONI[1] / 9)), "/home/nico/progetti/mp3player/immagini/logo.jpeg", scala)
contenitore = Container(DIMENSIONI, (0, 0), schermo, (255, 44, 76))
barra = Container((DIMENSIONI[0] - 100, 80), (50, 550), None, None)
startBtn = Button((100, 80), ((barra.dimensions[0] / 8) * 3, 0), 15, (255, 255, 255), musica, [Image(None, miaCartella + "/immagini/play.png", 0.2), Image(None, miaCartella + "/immagini/pause.png", 0.15)], None)
previousBtn = Button((100, 80), (0, 0), 15, (255, 255, 255), precedente, [Image(None, miaCartella + "/immagini/previous.png", 0.3)], None)
nextBtn = Button((100, 80), ((barra.dimensions[0] / 8) * 6, 0), 15, (255, 255, 255), prossima, [Image(None, miaCartella + "/immagini/next.png", 0.23)], None)
if len(sys.argv) > 1:
    canzoni = sys.argv[1]
    nome = canzoni[canzoni.rfind("/") + 1 :].removesuffix(".mp3")
    titolo = Text((foto.position[0], DIMENSIONI[1] / 9 + 30 + foto.surface.get_height()), nome, 30, miaCartella + "/fontbello.ttf", (0, 0, 0))
    musica(True)
else:
    canzoni = os.listdir(miaCartella + "/audio")
    titolo = Text((foto.position[0], DIMENSIONI[1] / 9 + 30 + foto.surface.get_height()), canzoni[indice].removesuffix(".mp3"), 30, miaCartella + "/fontbello.ttf", (0, 0, 0))

contenitore.add(titolo)
contenitore.add(foto)
contenitore.add(barra)
barra.add(startBtn)
barra.add(previousBtn)
barra.add(nextBtn)

loop = True
while loop:
    eventi = pygame.event.get()
    for evento in eventi:
        if evento.type == pygame.QUIT:
            loop = False 
    contenitore.refreshui(eventi.copy())
    pygame.display.flip()

pygame.quit()