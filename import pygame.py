import pygame
import random
import time

# Define constants
SIZE = 16
WINDOW_WIDTH = 518
WINDOW_HEIGHT = 576

# Define colors
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

class Square:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def get_distance(self, x, y):
        return abs(self.x - x) + abs(self.y - y)

class SinglyLinkedList:
    class Node:
        def __init__(self, element, next_node=None):
            self.element = element
            self.next = next_node

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, element):
        new_node = self.Node(element, self.head)
        self.head = new_node
        if self.tail is None:
            self.tail = new_node
        self.size += 1

    def add_after(self, element, node):
        new_node = self.Node(element, node.next)
        node.next = new_node
        if node == self.tail:
            self.tail = new_node
        self.size += 1

    def restart_list(self):
        self.tail = self.head
        if self.head:
            self.head.next = None

class SnakeAI:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.running = True
        self.snake = SinglyLinkedList()
        self.snake.add_first(Square(64, 64))
        self.food_x, self.food_y = 0, 0
        self.create_food()

    def create_food(self):
        while True:
            self.food_x = random.randint(1, 30) * SIZE
            self.food_y = random.randint(1, 30) * SIZE
            collision = False
            node = self.snake.head
            while node:
                if node.element.x == self.food_x and node.element.y == self.food_y:
                    collision = True
                    break
                node = node.next
            if not collision:
                break

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update_snake(self):
        # Move snake forward
        head = self.snake.head.element
        new_head = Square(head.x, head.y - SIZE)  # Move up as default

        # Collision with food
        if new_head.x == self.food_x and new_head.y == self.food_y:
            self.snake.add_first(new_head)
            self.create_food()
        else:
            # Move forward without growing
            self.snake.add_first(new_head)
            self.snake.tail = self.snake.tail.next

        # Collision detection with walls or itself
        if (new_head.x < 0 or new_head.x >= WINDOW_WIDTH or
                new_head.y < 0 or new_head.y >= WINDOW_HEIGHT):
            self.running = False

    def draw(self):
        self.screen.fill(BLACK)

        # Draw food
        pygame.draw.rect(self.screen, RED, (self.food_x, self.food_y, SIZE, SIZE))

        # Draw snake
        node = self.snake.head
        first = True
        while node:
            color = YELLOW if first else WHITE
            pygame.draw.rect(self.screen, color, (node.element.x, node.element.y, SIZE, SIZE))
            node = node.next
            first = False

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update_snake()
            self.draw()
            self.clock.tick(10)

if __name__ == "__main__":
    game = SnakeAI()
    game.run()
    pygame.quit()
