import pygame
pygame.init()

WIDTH = 500
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH,HEIGHT))
bg = pygame.image.load("lesson 3-rocket/images/bg.png")
rocket = pygame.image.load("lesson 3-rocket/images/rocket.png")
rocketx=250
rockety=250
#print(pygame.font.get_fonts())
font = pygame.font.SysFont("felixtitling",50)
while True:
    rockety+=0.05
    if rockety>470:
        screen.blit(bg,(0,0))
        text=font.render("GAME OVER",True,"red")
        screen.blit(text,(100,250))
    else:
        screen.blit(bg,(0,0))
        screen.blit(rocket,(rocketx,rockety))
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and rockety>0:
                rockety -= 10
            if event.key == pygame.K_DOWN and rockety<430:
                rockety += 10
            if event.key == pygame.K_LEFT and rocketx>0:
                rocketx -= 10
            if event.key == pygame.K_RIGHT and rocketx<430:
                rocketx += 10
        if event.type == pygame.QUIT:
            pygame.quit()
    
    pygame.display.update()