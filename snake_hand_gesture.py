import cv2
import mediapipe as mp
import pygame
import random

# ---------- PYGAME SETUP ----------
pygame.init()
WIDTH, HEIGHT = 600, 400
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hand Gesture Snake")

clock = pygame.time.Clock()
BLOCK = 20

# Colors
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# ---------- SNAKE ----------
snake = [(100, 100)]
direction = "RIGHT"

food = (
    random.randrange(0, WIDTH, BLOCK),
    random.randrange(0, HEIGHT, BLOCK)
)

# ---------- HAND TRACKING ----------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7)
cap = cv2.VideoCapture(0)

# ---------- MAIN LOOP ----------
running = True
while running:
    clock.tick(10)
    win.fill(BLACK)

    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    # HAND → DIRECTION
    if result.multi_hand_landmarks:
        hand = result.multi_hand_landmarks[0]
        x = int(hand.landmark[8].x * WIDTH)
        y = int(hand.landmark[8].y * HEIGHT)

        head_x, head_y = snake[0]

        if abs(x - head_x) > abs(y - head_y):
            direction = "LEFT" if x < head_x else "RIGHT"
        else:
            direction = "UP" if y < head_y else "DOWN"

    # MOVE SNAKE
    x, y = snake[0]
    if direction == "LEFT":
        x -= BLOCK
    elif direction == "RIGHT":
        x += BLOCK
    elif direction == "UP":
        y -= BLOCK
    elif direction == "DOWN":
        y += BLOCK

    new_head = (x, y)

    if (
        new_head in snake or
        x < 0 or y < 0 or
        x >= WIDTH or y >= HEIGHT
    ):
        running = False

    snake.insert(0, new_head)

    if new_head == food:
        food = (
            random.randrange(0, WIDTH, BLOCK),
            random.randrange(0, HEIGHT, BLOCK)
        )
    else:
        snake.pop()

    for block in snake:
        pygame.draw.rect(win, GREEN, (*block, BLOCK, BLOCK))

    pygame.draw.rect(win, RED, (*food, BLOCK, BLOCK))
    pygame.display.update()

    cv2.imshow("Hand Tracking", frame)
    if cv2.waitKey(1) == 27:
        running = False

# ---------- CLEANUP ----------
cap.release()
cv2.destroyAllWindows()
pygame.quit()
