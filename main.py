import pygame
from random import randint

class Sprite:
    def __init__(self, center, image):
        self.image = image
        self.rect = image.get_frect(center = center)
    def render(self):
        surface.blit(self.image, self.rect)


class Player(Sprite):
    def __init__(self, center, image, speed, btn_up, btn_down):
        super().__init__(center, image)
        self.speed = speed
        self.btn_up = btn_up
        self.btn_down = btn_down
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[self.btn_up]:
            self.rect.y -= self.speed
        if keys[self.btn_down]:
            self.rect.y += self.speed
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 600:
            self.rect.bottom = 600
            

class Ball(Sprite):
    def __init__(self, center, image, speed):
        super().__init__(center, image)
        self.speed = speed
        self.direction = pygame.Vector2(1,0)
    def update(self):
        self.rect.move_ip(self.direction * self.speed)    
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 600:
            self.rect.bottom = 600
            self.direction.y = -direction.y


def restart():
    left_player.rect.center = [100, 300]
    right_player.rect.center = [900, 300]
    ball.rect.center = [400, 300]
    ball.speed = 8
    ball.direction.update(1, 0)

pygame.init()

window = pygame.Window("Ping Pong", [1000, 600])
surface= window.get_surface()
clock = pygame.Clock()
font = pygame.sysfont.SysFont('Arial', 64)

player_image = pygame.image.load('250px-GoldenFryingPan.png').convert_alpha()
player_image = pygame.transform.scale(player_image, [200, 200])

ball_image = pygame.image.load('7003498752 (3).jpg').convert_alpha()
ball_image = pygame.transform.scale(ball_image, [30, 30])

right_player = Player([900, 300], player_image , 12, pygame.K_UP, pygame.K_DOWN)
left_player = Player([100, 300], player_image , 12, pygame.K_w, pygame.K_s)
ball = Ball([500, 300], ball_image, 8)

running = True

left_score = 0
right_score = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.WINDOWCLOSE:
            running = False

    right_player.update()
    left_player.update()
    ball.update()


    if ball.rect.colliderect(right_player.rect) or ball.rect.colliderect(left_player.rect):
        ball.direction.x = -ball.direction.x
        ball.direction.rotate_ip(randint(-20, 20))
        ball.speed += 0.5

    if ball.rect.left < 0:
        left_score += 1
        restart()

    if ball.rect.right > 1000:
        right_score += 1
        restart()

    surface.fill("white")

    right_player.render()
    left_player.render()
    ball.render()

    text = f"{left_score}|{right_score}"
    image = font.render(text, True, 'red')
    surface.blit(image, image.get_rect(midtop=[500, 10]))
    
    window.flip()

    clock.tick(60)
