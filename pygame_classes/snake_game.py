# snake game 
import pygame
from pygame.math import Vector2
import sys
import random


GREEN = (123,204,96) # screen color  green value
dark_green = (43,51,24) # dark green color value for food
cell_size = 25
number_of_cells = 20
screen = pygame.display.set_mode((cell_size * number_of_cells , cell_size * number_of_cells)) # set screen size

pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

class Food:
    def __init__(self):
        self.position =  self.ganerate_random_pos() #befor : Vector2(5,6)

    def draw(self):
        food_rec = pygame.Rect(self.position.x * cell_size , self.position.y * cell_size ,cell_size , cell_size )
        pygame.draw.rect(screen,dark_green, food_rec , 0 ,9)
        #screen.blit(food_image , food_rec)
    
    def ganerate_random_pos(self):
        x = random.randint( 0 , number_of_cells -1)
        y = random.randint(0 , number_of_cells -1)
        position = Vector2(x,y)
        return position

class Snake:
    def __init__(self):
        self.body = [Vector2(6,9),Vector2(5,9),Vector2(4,9)]
        self.direction = Vector2(1,0)


    def draw(self):
        for segment in self.body:
            segment_rec = (segment.x *cell_size , segment.y * cell_size ,cell_size,cell_size)
            pygame.draw.rect(screen , dark_green , segment_rec , 0 ,9)
    
    def update(self):
        self.body = self.body[:-1] # this list method is used to remove te last index value 
        self.body.insert(0 , self.body[0] + self.direction)


#food_image = pygame.image.load("pygame_classes/food.png")
food  = Food()
snake = Snake()

SNAKE_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SNAKE_UPDATE,200)


while True:
    for event in pygame.event.get():
        if event.type == SNAKE_UPDATE:
            snake.update()
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                pass
            elif event.key == pygame.K_DOWN:
                pass
            elif event.key == pygame.K_RIGHT:
                pass
            elif event.key == pygame.K_LEFT:
                pass
    #snake.update()

    screen.fill(GREEN)
    food.draw()
    snake.draw()
    pygame.display.update()
    clock.tick(60) # set fps



