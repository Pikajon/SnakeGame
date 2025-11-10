class Snake_extra:
	def __init__(self, body):
		self.speed = 10
		self.body = body
		self.head = self.body[0]
		self.direction = "RIGHT"
		self.change_direction = self.direction
		self.score = 0
		self.alive = True
		self.tail = self.body[-1]

	def hit_wall(self, height, width):
		if self.head[0] < 0 or self.head[0] > width:
			self.alive = False

		if self.head[1] < 0 or self.head[1] > height:
			self.alive = False


	def hit_body(self):
		for i in range(1, len(self.body)):
			if self.head[0] == self.body[i][0] and self.head[1] == self.body[i][1]:
				self.alive = False

	def move(self):
		if self.change_direction == "RIGHT" and self.direction != "LEFT":
			self.direction = "RIGHT"
		if self.change_direction == "LEFT" and self.direction != "RIGHT":
			self.direction = "LEFT"
		if self.change_direction == "UP" and self.direction != "DOWN":
			self.direction = "UP"
		if self.change_direction == "DOWN" and self.direction != "UP":
			self.direction = "DOWN"

		new_head = list(self.head)

		if self.direction == "RIGHT":
			new_head[0] += 10
		if self.direction == "LEFT":
			new_head[0] -= 10
		if self.direction == "UP":
			new_head[1] -= 10
		if self.direction == "DOWN":
			new_head[1] += 10

		self.body.insert(0, list(new_head))
		self.head = self.body[0]
		self.tail = self.body.pop(-1)

	def add_length(self):
		self.body.append(self.tail)

	#self.body = [[100, 50], [90, 50], [80, 50], [70, 50]]