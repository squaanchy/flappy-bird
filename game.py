from random import randint
import pygame

class Bird:
    def __init__(self):
        pygame.mixer.init(buffer=2048)
        self.vel = pygame.Vector2(0, 0)
        self.falling = True
        self.hit_sound = pygame.mixer.Sound("audio/hit.wav")
        self.die_sound = pygame.mixer.Sound("audio/die.wav")
        self.bird = None
        self.game_over = False
        self.pos = pygame.Vector2(130, 180)
        self.bird_s = pygame.Rect(self.pos, (18, 18))
        self.poslist = [pygame.Vector2(420, 800), pygame.Vector2(420, 0), pygame.Vector2(650, 0), pygame.Vector2(650, 500)]
        self.pipelist = [pygame.Rect(self.poslist[0], (48, 1000)), pygame.Rect(self.poslist[1], (48, 320)), pygame.Rect(self.poslist[2], (48, 320)), pygame.Rect(self.poslist[3], (48, 320))]
        self.grounds = pygame.Rect(0, 440, 1800, 1000)
        self.counter = 0
        self.score = 0
        self.sound_cooldown = 0
        self.angle = 0
        self.ground = None
        self.pipe_img = pygame.image.load("sprites/pipe-green.png").convert()
        self.og_image = pygame.image.load("sprites/yellowbird-midflap.png").convert()
        self.bird_image = pygame.image.load("sprites/yellowbird-midflap.png").convert()
        self.bird_image = self.og_image
        self.ground_img = pygame.image.load("sprites/base.png").convert()
        self.score_font = pygame.font.Font("flappy-font.ttf", 50)


    def draw(self, window):
        for i, p in enumerate(self.pipelist):
            pipe = pygame.draw.rect(window, "#5EE270", p)
            if i == 1 or i == 2:
                flipped_pipe = pygame.transform.flip(self.pipe_img, False, True)
                pipe_flipped = flipped_pipe.get_rect(midbottom=p.midbottom)
                window.blit(flipped_pipe, pipe_flipped)
            else:
                window.blit(self.pipe_img, p.topleft)



        self.ground = pygame.draw.rect(window, "gray", self.grounds)
        self.bird = pygame.draw.rect(window, "#533846", self.bird_s)
        bird_rect = self.bird_image.get_rect(center=self.bird_s.center)
        window.blit(self.bird_image,  bird_rect)

        pygame.font.init()
        score_text = self.score_font.render(str(self.score), False, "white", "black").convert_alpha()
        score_rect = score_text.get_rect(center=((window.get_width() // 2), 100))

        window.blit(score_text, score_rect)
        window.blit(self.ground_img, self.grounds)

    def update(self, delta, grav):
        key = pygame.key.get_just_pressed()
        self.vel.y += delta * grav
        self.pos += self.vel * delta
        self.bird_s.center = self.pos

        if self.game_over == False:
            if self.poslist[0].x < -50 or self.poslist[1].x < -50:
                self.poslist[0].x = 410
                self.poslist[1].x = 410
                self.pipelist[1] = pygame.Rect(self.poslist[1], (48, randint(400, 500)))
                self.pipelist[0] = pygame.Rect(self.poslist[0], (48, randint(790, 1000)))
            else:
                self.poslist[0].x -= 3+self.score/100
                self.poslist[1].x -= 3+self.score/100

            if self.poslist[2].x < -50 or self.poslist[3].x < -50:
                self.poslist[2].x = 410
                self.poslist[3].x = 410
                self.pipelist[2] = pygame.Rect(self.poslist[2], (48, randint(330, 440)))
                self.pipelist[3] = pygame.Rect(self.poslist[3], (48, randint(380,450)))
            else:
                self.poslist[2].x -= 3+self.score/100
                self.poslist[3].x -= 3+self.score/100

            if self.grounds.x < -50:
                self.grounds.x = 0
            else:
                self.grounds.x -= 3+self.score/100

            if key[pygame.K_SPACE] and self.game_over == False:
                jump_sound = pygame.mixer.Sound("audio/wing.wav")
                pygame.mixer.Sound.play(jump_sound)
                self.vel.y = -300
                self.falling = False
            elif self.vel.y > 0 and self.game_over == False:
                self.falling = True
            self.bird_image = pygame.transform.rotate(self.og_image, self.angle)

            for pipe in self.pipelist:
                if self.bird.colliderect(pipe):
                    pygame.mixer.Sound.play(self.die_sound)
                    self.game_over = True
            if self.bird_s.center > self.pipelist[self.counter].center:
                self.counter += 2
                self.score += 1
                collect_sound = pygame.mixer.Sound("audio/point.wav")
                pygame.mixer.Sound.play(collect_sound)
                if self.counter > 2:
                    self.counter = 0

            if self.ground.colliderect(self.bird):
                self.game_over = True

        else:
            if self.sound_cooldown == 0:
                pygame.mixer.Sound.play(self.hit_sound)
                self.sound_cooldown += 1
                if self.angle > -90:
                    self.angle -= 200 * delta
                self.bird_image = pygame.transform.rotate(self.og_image, self.angle)


        self.pipelist[0].center = self.poslist[0]
        self.pipelist[1].center = self.poslist[1]
        self.pipelist[2].center = self.poslist[2]
        self.pipelist[3].center = self.poslist[3]

        if pygame.key.get_pressed()[pygame.K_r]:
            self.angle = 0
            self.bird_image = pygame.transform.rotate(self.og_image, self.angle)
            self.game_over = False
            self.counter = 0
            self.score = 0
            self.sound_cooldown = 0
            self.poslist[0].x = 420
            self.poslist[1].x = 420
            self.poslist[2].x = 650
            self.poslist[3].x = 650
            self.pipelist = [pygame.Rect(self.poslist[0], (48, 1000)), pygame.Rect(self.poslist[1], (48, 320)),
                             pygame.Rect(self.poslist[2], (48, 320)), pygame.Rect(self.poslist[3], (48, 320))]
            self.pos.x, self.pos.y = 130, 180
            self.vel = pygame.Vector2(0, 0)
            self.bird_s.center = self.pos

        if self.ground.colliderect(self.bird):
            self.vel.y, self.vel.x = 0, 0
            self.pos.y = self.ground.top - 8

        if self.falling == False:
            if self.angle < 45:
                self.angle += 500 * delta
        else:
            if self.angle > -90: # or 45 idk
                self.angle -= 250 * delta

pygame.init()

screen = pygame.display.set_mode((288, 512))
pygame.display.set_caption("Flappy Bird: Rebirth")
clock = pygame.Clock()
running = True

bird = Bird()

while running:
    dt = clock.tick(60) / 1000
    gravity = 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((30, 30, 30))
    bg_img = pygame.image.load("sprites/background-day.png").convert()
    screen.blit(bg_img, (0, 0))
    bird.draw(screen)
    bird.update(dt, gravity)
    pygame.display.flip()


pygame.quit()
