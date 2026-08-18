import asyncio
import pygame
import time
from snake import Snake
from fruit import Fruit


height = 800
width = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")
black = pygame.Color(0,0,0)
green = pygame.Color(0,255,0)
red = pygame.Color(255,0,0)
white = pygame.Color(255, 255, 255)
score = 0
clock = pygame.time.Clock()
fruit = Fruit(800, 600)
snake = Snake()
pygame.init()  

def fruiteaten():
	#if the fruit's coordinates is the same as the heads's
	#this is true and will add 1 to your score
	if snake.head[0] == fruit.location[0] and snake.head[1] == fruit.location[1]:
		global score
		score += 1
		return True
	else:
		return False

def showscore(self, color, font, size):
	#This stores the font, size, and also renders the
	#score to the board and blits it
	score_font = pygame.font.SysFont(font, size)
	score_surface = score_font.render(f"Score: {score}", True, color)
	score_rect = score_surface.get_rect()  # Creates a rectangular object for our score

	screen.blit(score_surface, score_rect)

def lose():
	#similar to showscore, this selects the font and size then blits it
	#however, midtop makes it show right in the middle.
	gameover_font = pygame.font.SysFont("arial", 50)
	gameover_surface = gameover_font.render(f"Your score: {score}", True, red)
	gameover_rect = gameover_surface.get_rect()
	gameover_rect.midtop = (width / 2, height / 4)
	screen.blit(gameover_surface, gameover_rect)
	time.sleep(5)  # Add in time delay of 5 seconds before our game quits automatically
	pygame.quit()  # Quits the Pygame modules
	quit()  # Quits the screen

async def main():
	while True:
		screen.fill(black)
		for event in pygame.event.get():
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_RIGHT:
					snake.change_direction = 'RIGHT'
				if event.key == pygame.K_LEFT:
					snake.change_direction = 'LEFT'
				if event.key == pygame.K_UP:
					snake.change_direction = 'UP'
				if event.key == pygame.K_DOWN:
					snake.change_direction = 'DOWN'
		snake.move()
		pygame.draw.rect(screen, red, pygame.Rect(fruit.location[0], fruit.location[1], 10, 10))
		for block in snake.body:
			pygame.draw.rect(screen, green, pygame.Rect(block[0], block[1], 10, 10))
		eaten = fruiteaten()
		if eaten:
			fruit.respawn(800, 600)
			snake.add_length(True)
		else:
			snake.add_length(False)
		if snake.hit_wall(800, 600) == True or snake.hit_body() == True:
			lose()
		showscore(1, white, "arial", 25 )
		pygame.display.update()
		clock.tick(10)
		await asyncio.sleep(0)

	pygame.quit()

asyncio.run(main())