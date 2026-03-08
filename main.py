import pygame
import asteroid
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from shot import Shot
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
import sys
def main():

	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	pygame.time.Clock()


	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Shot.containers = (shots, updatable, drawable)

	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = updatable
	asteroid_field = AsteroidField()

	Player.containers = (updatable, drawable)
	player =  Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
	dt = 0
	while True:
		log_state()

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		updatable.update(dt)
		for asteroid in asteroids:
			for shot in shots:
				if shot.collides_with(asteroid):
					log_event("asteroid_shot")
					pygame.sprite.Sprite.kill(shot)
					Asteroid.split((asteroid))
		for asteroid in asteroids:
			if player.collides_with(asteroid):
				log_event("player_hit")
				print("Game over!")
				sys.exit()
		screen.fill("black")
		for obj in drawable:
			obj.draw(screen)
		pygame.display.flip()

		# limit framerate to 60 FPS
		dt = pygame.time.Clock().tick(60) / 1000

if __name__ == "__main__":
	main()
