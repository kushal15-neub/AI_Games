import pygame
import random
import sys

# Initialize Pygame
pygame.init()
pygame.font.init()

# Screen
WIDTH, HEIGHT = 600, 650  # Increased height further for better spacing
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Number Heist 💣")

# Colors
DARK_BLUE = (10, 10, 40)
WHITE = (255, 255, 255)
PURPLE = (120, 50, 220)
GOLD = (255, 215, 0)
RED = (220, 50, 50)
GREEN = (50, 220, 100)
BLUE = (100, 150, 255)
LIGHT_PURPLE = (180, 120, 255)

# Fonts
title_font = pygame.font.SysFont("arial", 50, bold=True)
main_font = pygame.font.SysFont("arial", 32, bold=True)
small_font = pygame.font.SysFont("arial", 26)
button_font = pygame.font.SysFont("arial", 28, bold=True)
feedback_font = pygame.font.SysFont("arial", 32, bold=True)  # Consistent feedback font

# Game state
secret = random.randint(1, 100)
attempts_left = 7
previous_diff = None
game_over = False
message = "Enter a number between 1-100"
guess = ""
result = ""
input_active = True

# UI Elements - Adjusted positions
input_box = pygame.Rect(WIDTH // 2 - 120, HEIGHT // 2 - 25, 240, 60)
input_box_color = LIGHT_PURPLE


def reset_game():
    global secret, attempts_left, previous_diff, game_over, message, guess, result, input_active
    secret = random.randint(1, 100)
    attempts_left = 7
    previous_diff = None
    game_over = False
    message = "Enter a number between 1-100"
    guess = ""
    result = ""
    input_active = True


def draw_button(x, y, width, height, color, text, text_color=WHITE):
    button_rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(screen, color, button_rect, border_radius=15)
    pygame.draw.rect(screen, WHITE, button_rect, 2, border_radius=15)
    button_text = button_font.render(text, True, text_color)
    screen.blit(
        button_text,
        (
            button_rect.x + (button_rect.width - button_text.get_width()) // 2,
            button_rect.y + (button_rect.height - button_text.get_height()) // 2,
        ),
    )
    return button_rect


def draw():
    screen.fill(DARK_BLUE)

    # Title section
    pygame.draw.rect(screen, (20, 20, 60), (0, 0, WIDTH, 80))
    pygame.draw.rect(screen, PURPLE, (0, 0, WIDTH, 80), 2)

    title = title_font.render("NUMBER HEIST", True, GOLD)
    shadow = title_font.render("NUMBER HEIST", True, (255, 180, 0))
    screen.blit(shadow, (WIDTH // 2 - title.get_width() // 2 + 3, 23))
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 20))

    # Game elements with better spacing
    instruct = small_font.render("Guess the vault combination (1-100)", True, BLUE)
    screen.blit(instruct, (WIDTH // 2 - instruct.get_width() // 2, 100))

    attempt_text = main_font.render(f"Attempts Remaining: {attempts_left}", True, WHITE)
    screen.blit(attempt_text, (WIDTH // 2 - attempt_text.get_width() // 2, 150))

    # Visual attempt counter (moved down slightly)
    for i in range(7):
        color = GREEN if i < attempts_left else RED
        pygame.draw.circle(screen, color, (100 + i * 60, 200), 12)

    # Input Box (position unchanged)
    pygame.draw.rect(screen, input_box_color, input_box, border_radius=12)
    pygame.draw.rect(screen, WHITE, input_box, 2, border_radius=12)

    if guess:
        input_text = main_font.render(guess, True, DARK_BLUE)
    else:
        input_text = small_font.render("Type your guess...", True, (80, 80, 120))

    text_y = input_box.y + (input_box.height - input_text.get_height()) // 2
    screen.blit(input_text, (input_box.x + 20, text_y))

    # Feedback Message - now with fixed position and consistent font
    feedback_color = WHITE  # Default
    if "JACKPOT" in message:
        feedback_color = GOLD
    elif "Warmer" in message:
        feedback_color = RED

    feedback = feedback_font.render(message, True, feedback_color)
    # Moved feedback down to y=300 (was 260)
    screen.blit(feedback, (WIDTH // 2 - feedback.get_width() // 2, 300))

    # Result Text - moved down to y=350 (was 320)
    if result:
        result_text = main_font.render(result, True, GOLD)
        screen.blit(result_text, (WIDTH // 2 - result_text.get_width() // 2, 350))

    # Play Again Button - moved down slightly
    play_again_rect = None
    if game_over:
        play_again_rect = draw_button(
            WIDTH // 2 - 120, HEIGHT - 120, 240, 60, PURPLE, "PLAY AGAIN"
        )

        if "JACKPOT" in message:
            pygame.draw.circle(
                screen, GOLD, (random.randint(0, WIDTH), random.randint(0, 200)), 3
            )
            pygame.draw.circle(
                screen, GOLD, (random.randint(0, WIDTH), random.randint(0, 200)), 2
            )

    return play_again_rect


# ... (rest of your code remains the same) ...


def main():
    global guess, attempts_left, previous_diff, game_over, message, result, secret, input_box_color, input_active

    clock = pygame.time.Clock()
    play_again_button = None

    # Animation variables
    input_pulse = 0
    pulse_direction = 1

    while True:
        current_time = pygame.time.get_ticks()

        # Input box pulsing animation when active
        if input_active and not game_over:
            input_pulse += pulse_direction * 0.5
            if input_pulse > 10 or input_pulse < 0:
                pulse_direction *= -1
            input_box_color = (
                min(180 + input_pulse, 200),
                min(120 + input_pulse, 140),
                min(255, 255),
            )

        play_again_button = draw()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                # Toggle input box active state
                if input_box.collidepoint(event.pos):
                    input_active = True
                else:
                    input_active = False

                # Handle play again button
                if (
                    game_over
                    and play_again_button
                    and play_again_button.collidepoint(event.pos)
                ):
                    reset_game()

            if not game_over and input_active:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        guess = guess[:-1]
                    elif event.key == pygame.K_RETURN and guess:
                        if guess.isdigit():
                            num = int(guess)
                            if 1 <= num <= 100:
                                if num == secret:
                                    message = "🎯 JACKPOT! VAULT UNLOCKED!"
                                    result = f"The secret number was: {secret}"
                                    game_over = True
                                    input_active = False
                                else:
                                    current_diff = abs(secret - num)
                                    if previous_diff is None:
                                        message = (
                                            "Too high!" if num > secret else "Too low!"
                                        )
                                    else:
                                        if current_diff < previous_diff:
                                            message = "🔥 Getting Warmer!"
                                        elif current_diff > previous_diff:
                                            message = "🧊 Getting Colder!"
                                        else:
                                            message = "Same distance..."
                                    previous_diff = current_diff
                                    attempts_left -= 1
                                    if attempts_left == 0:
                                        message = "💥 HEIST FAILED!"
                                        result = f"The vault code was: {secret}"
                                        game_over = True
                                        input_active = False
                            else:
                                message = "🚫 Number must be 1-100!"
                        else:
                            message = "❗ Numbers only please!"
                        guess = ""
                    elif event.unicode.isdigit() and len(guess) < 3:
                        guess += event.unicode

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
