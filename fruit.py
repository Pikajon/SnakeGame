import random

class Fruit:
	def __init__(self, height, width):
		self.location = [random.randint(1, (width // 10)) * 10, random.randint(1, (height // 10)) * 10]

	def respawn(self, height, width):
		self.location = [random.randint(1, (width // 10)) * 10, random.randint(1, (height // 10)) * 10]