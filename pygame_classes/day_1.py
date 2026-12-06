import pygame

#initialize
pygame.init()

clock = pygame.Clock()
#colors
white = (255,0,0)
black = (0,0,0)
red = (255,0,0)

game_display = pygame.display.set_mode((500,500))
pygame.display.update()
x = 200
y = 200
x_change = 0
y_change = 0
game_over = False

steps = 10

while game_over == False:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        if event.type == pygame.KEYDOWN: # ye check karega ke koi key press hua hai hai ya nahi
            if event.key == pygame.K_LEFT:
                x_change += steps
            if event.key == pygame.K_RIGHT:
                x_change -= steps
            if event.key == pygame.K_UP:
                y_change += steps
            if event.key == pygame.K_DOWN:
                y_change -= steps
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT or event.key == pygame.K_LEFT \
            or event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                x_change = 0
                y_change = 0 


    game_display.fill(black)
    x = x - x_change
    y = y - y_change
    clock.tick(50)
    pygame.draw.rect(game_display , white ,[x,y,50,50])
    pygame.display.update()



pygame.quit()
quit()