import sys
import math
import time
import pygame

# --- Config ---
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 700
FPS = 60

# --- Asset paths (relative to this script working dir) ---
ASSETS = {
    "background": "background.png",
    "green_tank": "green.png",
    "green_tank_broken": "green_broken.png",
    "green_bullet": "green_bullet.png",
    "red_tank": "red.png",
    "red_tank_broken": "red_broken.png",
    "red_bullet": "red_bullet.png",
    "green_base": "green_base.png",
    "red_base": "red_base.png",
}


TANK_SCALE = 0.2
BULLET_SCALE = 0.2
BASE_SCALE = 0.2


def load_image(path: str, scale: float = 1.0):
    img = pygame.image.load(path).convert_alpha()
    if scale != 1.0:
        w = max(1, int(img.get_width() * scale))
        h = max(1, int(img.get_height() * scale))
        img = pygame.transform.smoothscale(img, (w, h))
    return img


class Bullet(pygame.sprite.Sprite):
    def __init__(self, image, x, y, vx, vy, angle_deg, friendly: bool):
        super().__init__()
        self.base_image = image
        self.image = image
        self.rect = self.image.get_rect(center=(x, y))
        self.vx = vx
        self.vy = vy
        self.angle_deg = angle_deg
        self.friendly = friendly  # True if fired by green player

    def update(self, dt: float, screen_w: int, screen_h: int):
        self.rect.centerx += self.vx * dt
        self.rect.centery += self.vy * dt
        if self.rect.right < 0 or self.rect.left > screen_w or self.rect.bottom < 0 or self.rect.top > screen_h:
            self.kill()

    def draw(self, screen: pygame.Surface):
        screen.blit(self.image, self.rect)


class Base:
    def __init__(self, image, x, y, color, w_indicator=250, h_indicator=15):
        self.image = image
        self.rect = self.image.get_rect(center=(x, y))
        self.shots = 0
        self.color = color
        self.w_indicator = w_indicator
        self.h_indicator = h_indicator

    def draw(self, screen: pygame.Surface):
        screen.blit(self.image, self.rect)
        # health bar drawn below base to mimic arcade version
        indent = self.shots * 25
        pygame.draw.rect(screen, self.color,
                         pygame.Rect(self.rect.centerx - indent / 2, self.rect.centery + 320,
                                     self.w_indicator - indent, 9))
        pygame.draw.rect(screen, (255, 0, 0),
                         pygame.Rect(self.rect.centerx - self.w_indicator / 2, self.rect.centery + 320,
                                     self.w_indicator, 15), 3)

    def update_with_bullets(self, bullets: pygame.sprite.Group):
        # bullets hit base regardless of side (matches original behavior for both bases)
        for b in list(bullets):
            if self.rect.colliderect(b.rect):
                b.kill()
                if self.shots < 10:
                    self.shots += 1


class Tank:
    def __init__(self, image, broken_image, x, y, angle_deg=0, friendly=True):
        self.image = image
        self.broken_image = broken_image
        self.texture = image
        self.rect = self.texture.get_rect(center=(x, y))
        self.angle_deg = angle_deg
        self.friendly = friendly
        self.active = True
        self.shots = 0

        # cached direction unit vector
        self.part_x = 0
        self.part_y = 0
        self.change_x = 0
        self.change_y = 0

    def rotate(self, delta_angle):
        self.angle_deg += delta_angle

    def move(self, vx, vy):
        self.rect.centerx += vx
        self.rect.centery += vy

    def update_direction(self):
        rad = math.radians(self.angle_deg)
        self.part_x = math.cos(rad)
        self.part_y = math.sin(rad)

    def apply_motion(self, dt: float, speed_x: float, speed_y: float):
        self.rect.centerx += self.part_x * speed_x * dt
        self.rect.centery += self.part_y * speed_y * dt

    def clamp_to_screen(self, w: int, h: int):
        # keep tank entirely in bounds
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > w:
            self.rect.right = w
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > h:
            self.rect.bottom = h

    def take_hit_if_collision(self, bullets: pygame.sprite.Group):
        # Player green only takes hits from enemy bullets; enemy tanks only take hits from player bullets.
        for b in list(bullets):
            if not b.alive():
                continue
            if self.rect.colliderect(b.rect):
                if self.friendly and (not b.friendly):
                    b.kill()
                    self.shots += 1
                elif (not self.friendly) and b.friendly:
                    b.kill()
                    self.shots += 1

                if self.shots >= 5:
                    self.texture = self.broken_image
                    self.active = False
                    self.shots = 5

    def draw(self, screen: pygame.Surface):
        screen.blit(self.texture, self.rect)


class RedTankAI(Tank):
    def __init__(self, image, broken_image, x, y, green_ref, group_bullets, red_bullets_image, bullet_speed=200):
        super().__init__(image, broken_image, x, y, angle_deg=180, friendly=False)
        self.green_ref = green_ref
        self.group_bullets = group_bullets
        self.red_bullets_image = red_bullets_image
        self.bullet_time = time.time()
        self.bullet_speed = bullet_speed

        # match arcade version: move speed was effectively 1 px per frame, but we use dt.
        self.move_speed = 60

        # base/engagement ranges
        self.fire_range = 250
        self.base_range = 400

        self.green_base_ref = None  # will be set by main

    def set_green_base(self, base_obj: Base):
        self.green_base_ref = base_obj

    def fire(self):
        if time.time() - self.bullet_time >= 2 and self.active:
            # spawn bullet at tank center, direction per current angle
            rad = math.radians(self.angle_deg)
            vx = math.cos(rad) * self.bullet_speed
            vy = math.sin(rad) * self.bullet_speed
            b = Bullet(self.red_bullets_image, self.rect.centerx, self.rect.centery,
                       vx, vy, self.angle_deg, friendly=False)
            self.group_bullets.add(b)
            self.bullet_time = time.time()

    def update(self, dt: float):
        if not self.active:
            return

        # collisions
        # (hit processing uses global Tank.take_hit_if_collision)
        self.take_hit_if_collision(self.group_bullets)
        if not self.active:
            return

        # aim + move
        gx, gy = self.green_ref.rect.center
        dx = gx - self.rect.centerx
        dy = gy - self.rect.centery
        radius = math.hypot(dx, dy)

        if radius <= self.fire_range:
            self.angle_deg = math.degrees(math.atan2(dy, dx))
            self.update_direction()
            self.fire()
            self.rect.centerx += self.part_x * self.move_speed * dt
            self.rect.centery += self.part_y * self.move_speed * dt
        elif self.green_base_ref and math.hypot(self.green_base_ref.rect.centerx - self.rect.centerx,
                                               self.green_base_ref.rect.centery - self.rect.centery) <= self.base_range:
            dx = self.green_base_ref.rect.centerx - self.rect.centerx
            dy = self.green_base_ref.rect.centery - self.rect.centery
            self.angle_deg = math.degrees(math.atan2(dy, dx))
            self.update_direction()
            self.fire()
        else:
            # arcade: angle=180; center_x -= 1
            self.angle_deg = 180
            self.rect.centerx -= 60 * dt


class PlayerGreen(Tank):
    def __init__(self, image, broken_image, x, y):
        super().__init__(image, broken_image, x, y, angle_deg=0, friendly=True)
        self.active = True

        # Input state
        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        # Tank will face the movement direction (no more rotation-with-arrows)
        self.move_speed = 240      # px/sec


        self.bullet_time = time.time()
        self.shot_cooldown = 0.0  # arcade version: immediate fire on press

        # set externally
        self.group_bullets = None
        self.green_bullets_image = None

    def set_bullet_system(self, bullets_group: pygame.sprite.Group, bullet_image: pygame.Surface):
        self.group_bullets = bullets_group
        self.green_bullets_image = bullet_image

    def handle_keydown(self, key):
        # Movement mapping:
        # Right  -> move right
        # Up     -> move up
        # Down   -> move down
        # Left   -> move left
        if key == pygame.K_RIGHT:
            self.right_pressed = True
        elif key == pygame.K_LEFT:
            self.left_pressed = True
        elif key == pygame.K_UP:
            self.up_pressed = True
        elif key == pygame.K_DOWN:
            self.down_pressed = True
        elif key == pygame.K_SPACE:
            self.try_fire()

    def handle_keyup(self, key):
        if key == pygame.K_RIGHT:
            self.right_pressed = False
        elif key == pygame.K_LEFT:
            self.left_pressed = False
        elif key == pygame.K_UP:
            self.up_pressed = False
        elif key == pygame.K_DOWN:
            self.down_pressed = False


    def try_fire(self):
        if not self.active:
            return
        # no cooldown needed, but keep it for safety
        if time.time() - self.bullet_time < self.shot_cooldown:
            return

        # Spawn bullet from the FRONT of the tank
        self.update_direction()  # part_x/part_y from current angle_deg
        # offset so bullet spawns from the tank muzzle.
        # Images are small; using ~80% of the half-size works better visually than 50%.
        front_offset = max(self.rect.width, self.rect.height) * 0.95
        spawn_x = self.rect.centerx + self.part_x * front_offset
        spawn_y = self.rect.centery + self.part_y * front_offset


        bullet_speed = 420

        vx = self.part_x * bullet_speed
        vy = self.part_y * bullet_speed

        b = Bullet(self.green_bullets_image, spawn_x, spawn_y,
                   vx, vy, self.angle_deg, friendly=True)
        self.group_bullets.add(b)
        self.bullet_time = time.time()


    def update_player(self, dt: float):
        if not self.active:
            return

        # Movement mapping (screen axes):
        # Right -> +x, Left -> -x, Up -> -y, Down -> +y
        dx = 0
        dy = 0
        if self.right_pressed and not self.left_pressed:
            dx = 1
        elif self.left_pressed and not self.right_pressed:
            dx = -1

        if self.down_pressed and not self.up_pressed:
            dy = 1
        elif self.up_pressed and not self.down_pressed:
            dy = -1

        # Face movement direction for correct bullet spawn
        # If moving horizontally/vertically, set tank angle to match.
        if dx != 0 or dy != 0:
            # angle where 0 deg points to +x; 90 deg points to +y
            self.angle_deg = math.degrees(math.atan2(dy, dx))
            self.update_direction()

            self.rect.centerx += dx * self.move_speed * dt
            self.rect.centery += dy * self.move_speed * dt


        self.clamp_to_screen(SCREEN_WIDTH, SCREEN_HEIGHT)


        # hit detection
        self.take_hit_if_collision(self.group_bullets)

        if not self.active:
            # switch to broken texture already handled in take_hit_if_collision
            pass


def main():
    pygame.init()
    pygame.display.set_caption("Pygame Tanks")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # Load assets
    background = load_image(ASSETS["background"], 1.0)

    green_img = load_image(ASSETS["green_tank"], TANK_SCALE)
    green_broken = load_image(ASSETS["green_tank_broken"], TANK_SCALE)
    green_bullet_img = load_image(ASSETS["green_bullet"], BULLET_SCALE)

    red_img = load_image(ASSETS["red_tank"], TANK_SCALE)
    red_broken = load_image(ASSETS["red_tank_broken"], TANK_SCALE)
    red_bullet_img = load_image(ASSETS["red_bullet"], BULLET_SCALE)

    green_base_img = load_image(ASSETS["green_base"], BASE_SCALE)
    red_base_img = load_image(ASSETS["red_base"], BASE_SCALE)

    # Entities
    bullets = pygame.sprite.Group()

    green = PlayerGreen(green_img, green_broken, 90, 190)
    green.set_bullet_system(bullets, green_bullet_img)

    green_base = Base(green_base_img, 165, 350, color=(255, 255, 0))
    red_base = Base(red_base_img, 1035, 350, color=(255, 165, 0))

    red_tanks = []
    for i in range(1, 4):
        t = RedTankAI(red_img, red_broken, 800, 200 * i - 50, green, bullets, red_bullet_img)
        t.set_green_base(green_base)
        red_tanks.append(t)

    font_big = pygame.font.SysFont(None, 74)

    result = "run"  # run | win | losing
    run = True

    while run:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:
                green.handle_keydown(event.key)
            elif event.type == pygame.KEYUP:
                green.handle_keyup(event.key)

        if result == "run":
            # Update bullets
            bullets.update(dt, SCREEN_WIDTH, SCREEN_HEIGHT)

            # Update player
            green.update_player(dt)

            # Update bases collisions
            green_base.update_with_bullets(bullets)
            red_base.update_with_bullets(bullets)

            # Update red tanks AI
            for t in red_tanks:
                t.update(dt)

            # Win/lose logic (mirrors arcade logic)
            red_destroyed = sum(1 for t in red_tanks if not t.active)

            if green.shots >= 5 or green_base.shots >= 10:
                result = "losing"

            if red_base.shots >= 10 and red_destroyed == 3:
                result = "win"

        # Draw
        screen.blit(pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT)), (0, 0))

        for b in bullets:
            screen.blit(b.image, b.rect)

        green.draw(screen)
        green_base.draw(screen)
        red_base.draw(screen)
        for t in red_tanks:
            t.draw(screen)

        if result == "win":
            txt = font_big.render("You Won!!!", True, (255, 255, 0))
            screen.blit(txt, (250, SCREEN_HEIGHT / 2))
        elif result == "losing":
            txt = font_big.render("You Lost :(", True, (255, 135, 0))
            screen.blit(txt, (250, SCREEN_HEIGHT / 2))

        pygame.display.flip()

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()

