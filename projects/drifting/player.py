import pygame
class Player:
    def __init__(self,
                 pos:pygame.Vector2,
                 dir:pygame.Vector2 = pygame.Vector2(1, 0),
                 vel:pygame.Vector2 = pygame.Vector2(0, 0)):
        self.pos = pos
        self.dir = dir
        self.vel = vel

        self.linear_acc = 0.5
        self.angular_acc = 0.1
        self.friction = 0.95
        self.max_speed = 5.0

    def draw(self, surface: pygame.Surface):
        pygame.draw.circle(surface, "blue", self.pos, 10)
        pygame.draw.line(surface, "green", self.pos, self.pos + (self.dir * 20))
        pygame.draw.line(surface, "red", self.pos, self.pos + (self.vel * 20))

    def update_dir(self, rotation_dir: int):
        self.dir.rotate_rad_ip(self.angular_acc * rotation_dir)

    def update_vel(self, movement_dir: int):
        self.vel += self.dir * self.linear_acc * movement_dir

        self.vel *= self.friction

        if self.vel.length() > self.max_speed:
            self.vel.scale_to_length(self.max_speed)

    def update_pos(self):
        self.pos += self.vel
