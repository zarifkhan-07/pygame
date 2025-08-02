import pygame
pygame.init()
screen_width=600
screen_height=600
screen=pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Multiple Rectangles")
dark_blue=(0,102,102)
grey=(96,96,96)
screen_color=(30,215,215)
done=True
clock=pygame.time.Clock()
#dark_blue=r1
#grey=r2
r1_width=60
r1_height=60
r1=pygame.Rect(70,50,r1_width,r1_height)
r2=pygame.Rect(450,50,60,60)
x,y=30,30
while done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done=False
    
    pressed=pygame.key.get_pressed()
    if pressed[pygame.K_LEFT]:
        r1.x-=3
    if pressed[pygame.K_RIGHT]:
        r1.x+=3
    if pressed[pygame.K_UP]:
        r1.y-=3
    if pressed[pygame.K_DOWN]:
        r1.y+=3
    r1.x = max(0, min(r1.x, screen_width - r1_width))
    r1.y = max(0, min(r1.y, screen_height - r1_height))
    screen.fill(screen_color)
    pygame.draw.rect(screen,dark_blue,r1)
    pygame.draw.rect(screen,grey,r2)
    
    pygame.display.update()
    clock.tick(60)
pygame.quit()