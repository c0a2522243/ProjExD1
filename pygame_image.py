import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((800, 600))
    clock  = pg.time.Clock()
    bg_img = pg.image.load("fig/pg_bg.jpg")#練習1
    kkt_img = pg.image.load("fig/3.png")#練習3_1
    kkt_img = pg.transform.flip(kkt_img,True,False)#練習3_2
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: return

        x=tmr
        screen.blit(bg_img, [-x, 0])#練習2
        screen.blit(kkt_img, [300, 200])#練習4
        pg.display.update()
        tmr += 10       
        clock.tick(200)#練習6


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()