import pygame
import time
from snakeextra import Snake_extra
from fruit import Fruit
fruit_num = int(input("How many fruits do you want?"))

height = 800
width = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")
black = pygame.Color(0,0,0)
green = pygame.Color(0,255,0)
red = pygame.Color(255,0,0)
blue = pygame.Color(0, 0, 255)
white = pygame.Color(255, 255, 255)
clock = pygame.time.Clock()
fruits = [Fruit(800,600) for i in range(fruit_num)]
snake_1 = Snake_extra([[100, 50], [90, 50], [80, 50], [70, 50]])
snake_2 = Snake_extra([[100, 400], [90, 400], [80, 400], [70, 400]])
game_speed_d = 10
pygame.init()

def showscore(self, color, font, size):
	#This stores the font, size, and also renders the
	#score to the board and blits it
	score_font = pygame.font.SysFont(font, size)
	score_text1 = score_font.render(f"Score: {snake_1.score}", True, red)
	score_text2 = score_font.render(f"Score: {snake_2.score}", True, blue)
	score_rect1 = score_text1.get_rect()
	score_rect2 = score_text2.get_rect()
	score_rect2.topright = (width, 0)
	screen.blit(score_text1, score_rect1)
	screen.blit(score_text2, score_rect2)

def lose():
	#similar to showscore, this selects the font and size then blits it
	#however, midtop makes it show right in the middle.
	gameover_font = pygame.font.SysFont("arial", 20)
	gameover_surface = gameover_font.render(f"Player 1 score: {snake_1.score}   Player 2 score: {snake_2.score}", True, red)
	gameover_rect = gameover_surface.get_rect()
	gameover_rect.midtop = (width / 2, height / 4)
	screen.blit(gameover_surface, gameover_rect)
	time.sleep(5)  # Add in time delay of 5 seconds before our game quits automatically
	pygame.quit()  # Quits the Pygame modules
	quit()  # Quits the screen

def fruiteaten(fruit):
	#if the fruit's coordinates is the same as the heads's
	#this is true and will add 1 to your score
	if snake_1.alive == True:
		if snake_1.head[0] == fruit.location[0] and snake_1.head[1] == fruit.location[1]:
			snake_1.add_length()
			snake_1.score += 1
			return True
		else:
			return False
def fruiteaten_2(fruit):
	if snake_2.alive == True:
		if snake_2.head[0] == fruit.location[0] and snake_2.head[1] == fruit.location[1]:
			snake_2.add_length()
			snake_2.score += 1
			return True
		else:
			return False

def battle(snake_1, snake_2):
	if snake_1.head in snake_2.body:
		if snake_1.score > snake_2.score:
			snake_2.alive = False
		else:
			snake_1.alive = False
	if snake_2.head in snake_1.body:
		if snake_1.score > snake_2.score:
			snake_2.alive = False
		else:
			snake_1.alive = False

def speed_setter(snake_1, snake_2):
	total_score = snake_1.score + snake_2.score
	global game_speed_d
	if total_score % 5 == 0:
		game_speed_d += 2
while True:
	screen.fill(black)
	for event in pygame.event.get():
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_RIGHT:
				snake_1.change_direction = 'RIGHT'
			if event.key == pygame.K_LEFT:
				snake_1.change_direction = 'LEFT'
			if event.key == pygame.K_UP:
				snake_1.change_direction = 'UP'
			if event.key == pygame.K_DOWN:
				snake_1.change_direction = 'DOWN'

		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_d:
				snake_2.change_direction = 'RIGHT'
			if event.key == pygame.K_a:
				snake_2.change_direction = 'LEFT'
			if event.key == pygame.K_w:
				snake_2.change_direction = 'UP'
			if event.key == pygame.K_s:
				snake_2.change_direction = 'DOWN'

	if snake_1.alive == True:
		snake_1.move()
		for block in snake_1.body:
			pygame.draw.rect(screen, green, pygame.Rect(block[0], block[1], 10, 10))

	if snake_2.alive == True:
		snake_2.move()
		for block in snake_2.body:
			pygame.draw.rect(screen, blue, pygame.Rect(block[0], block[1], 10, 10))

	battle(snake_1, snake_2)

	for fruit in fruits:
		pygame.draw.rect(screen, red, pygame.Rect(fruit.location[0], fruit.location[1], 10, 10))
		eaten_1 = fruiteaten(fruit)
		eaten_2 = fruiteaten_2(fruit)
		if eaten_1 or eaten_2:
			fruit.respawn(800, 600)

	snake_1.hit_wall(800, 600)
	snake_1.hit_body()
	snake_2.hit_wall(800, 600)
	snake_2.hit_body()
	showscore(1, white, "arial", 25 )
	if snake_1.alive == False and snake_2.alive == False:
		lose()
	pygame.display.update()
	clock.tick(game_speed_d)

