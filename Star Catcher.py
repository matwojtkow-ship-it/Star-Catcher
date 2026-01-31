import pygame
import random
import sys

pygame.init()

# OKNO
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Catcher")

clock = pygame.time.Clock()

# KOLORY
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 120, 255)
YELLOW = (255, 255, 0)
GRAY = (150, 150, 150)

# CZCIONKI
font = pygame.font.SysFont("Arial", 32)
big_font = pygame.font.SysFont("Arial", 64)

# PRZYCISK
button_width = 220
button_height = 60
button_x = WIDTH // 2 - button_width // 2
button_y = HEIGHT // 2 + 40
button_rect = pygame.Rect(button_x, button_y, button_width, button_height)


def draw_button(text):
    pygame.draw.rect(screen, GRAY, button_rect)
    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect(center=button_rect.center)
    screen.blit(text_surface, text_rect)


def game_loop():
    
    player_width = 100
    player_height = 20
    player_x = WIDTH // 2 - player_width // 2
    player_y = HEIGHT - 50
    player_speed = 7

    
    star_size = 20
    star_x = random.randint(0, WIDTH - star_size)
    star_y = -star_size
    star_speed = 5

    score = 0
    running = True

    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # STEROWANIE
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed

        
        if player_x < 0:
            player_x = 0
        if player_x > WIDTH - player_width:
            player_x = WIDTH - player_width

       
        star_y += star_speed

        
        if (
            star_y + star_size >= player_y
            and star_x + star_size >= player_x
            and star_x <= player_x + player_width
        ):
            score += 1
            star_x = random.randint(0, WIDTH - star_size)
            star_y = -star_size
            star_speed += 0.3

       
        if star_y > HEIGHT:
            return score

       
        screen.fill(BLACK)

        pygame.draw.rect(
            screen,
            BLUE,
            (player_x, player_y, player_width, player_height)
        )

        pygame.draw.circle(
            screen,
            YELLOW,
            (star_x + star_size // 2, star_y + star_size // 2),
            star_size // 2
        )

        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.update()


def game_over_screen(final_score):
    while True:
        screen.fill(BLACK)

        game_over_text = big_font.render("GAME OVER", True, WHITE)
        score_text = font.render(f"Your score: {final_score}", True, WHITE)

        screen.blit(game_over_text, (WIDTH // 2 - 180, HEIGHT // 2 - 120))
        screen.blit(score_text, (WIDTH // 2 - 110, HEIGHT // 2 - 50))

        draw_button("PLAY AGAIN")

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    return


# GŁÓWNA PĘTLA 
while True:
    final_score = game_loop()
    game_over_screen(final_score)