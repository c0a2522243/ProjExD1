import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((800, 600))
    clock  = pg.time.Clock()
    bg_img = pg.image.load("fig/pg_bg.jpg")#練習1
    bg_img2 = pg.transform.flip(bg_img,True,False)#練習8
    kkt_img = pg.image.load("fig/3.png")#練習3_1
    kkt_img = pg.transform.flip(kkt_img,True,False)#練習3_2
    kkt_rct=kkt_img.get_rect()
    kkt_rct.center=300,200
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: return

        key_lst = pg.key.get_pressed()  
        
        kkt_rct.move_ip(-1, 0)
        if key_lst[pg.K_UP]:  
            kkt_rct.move_ip(0, -1)
        if key_lst[pg.K_DOWN]:  
            kkt_rct.move_ip(0, +1)
        if key_lst[pg.K_LEFT]:  
            kkt_rct.move_ip(-1, 0)
        if key_lst[pg.K_RIGHT]:  
            kkt_rct.move_ip(+2, 0)

        x=tmr%3200#練習5
        screen.blit(bg_img, [-x, 0])#練習2
        screen.blit(bg_img2, [-x+1600, 0])#練習7
        screen.blit(bg_img, [-x+3200, 0])#練習9
        screen.blit(kkt_img, kkt_rct)#練習4
        pg.display.update()
        tmr += 1       
        clock.tick(200)#練習6


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()