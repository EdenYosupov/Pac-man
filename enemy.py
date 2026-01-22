from character import Character
class Enemy(Character):
    def __init__(self, center_x, center_y):
        super().__init__(center_x, center_y, 2)
        self.time_to_change_direction = 0

    def pick_new_direction(self):
        import random
        directions = [(0,1), (0,-1), (1,0), (-1,0) ,(0,0)]
        d = random.choice(directions)
        self.change_x = d[0]
        self.change_y = d[1]

        self.time_to_change_direction = random.uniform(0.3, 1.0)

    def update(self, delta_time=1/60):
        if self.time_to_change_direction <= 0:
            self.pick_new_direction()
        else:
            self.time_to_change_direction -= delta_time
        self.center_x += self.change_x * self.speed * delta_time
        self.center_y += self.change_y * self.speed * delta_time
