import pygame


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


window = pygame.Window("Ping Pong", [1000, 600])
surface= window.get_surface()
clock = pygame.Clock()

player_image = pygame.image.load('250px-GoldenFryingPan.png').convert_alpha()
player_image =pygame.transform.scale(player_image, [200, 200])

right_player = Player([900, 200], player_image , 12, pygame.K_UP, pygame.K_DOWN)
left_player = Player([100, 300], player_image , 12, pygame.K_w, pygame.K_s)


running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.WINDOWCLOSE:
            running = False

    right_player.update()
    left_player.update()
    surface.fill("white")

    right_player.render()
    left_player.render()
    window.flip()

    clock.tick(60)
