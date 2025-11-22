import pygame
import sys
import random
import os
import time

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 1000, 600
PADDLE_WIDTH, PADDLE_HEIGHT = 15, 100
BALL_SIZE = 15
PADDLE_SPEED = 7
BALL_SPEED_X, BALL_SPEED_Y = 7, 7
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FPS = 60
SCORE_LIMIT = 5

MENU = 0
SINGLE_PLAYER = 1
MULTIPLAYER = 2
GAME_OVER = 3

class Paddle:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PADDLE_WIDTH, PADDLE_HEIGHT)
        self.speed = PADDLE_SPEED
        self.score = 0
    
    def move(self, up=True):
        if up and self.rect.top > 0:
            self.rect.y -= self.speed
        elif not up and self.rect.bottom < HEIGHT:
            self.rect.y += self.speed
    
    def draw(self, screen):
        pygame.draw.rect(screen, WHITE, self.rect)

class Ball:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.rect = pygame.Rect(WIDTH // 2 - BALL_SIZE // 2, 
                               HEIGHT // 2 - BALL_SIZE // 2, 
                               BALL_SIZE, BALL_SIZE)
        self.speed_x = BALL_SPEED_X * random.choice((1, -1))
        self.speed_y = BALL_SPEED_Y * random.choice((1, -1))
    
    def move(self, game=None):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        
        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.speed_y *= -1
            if game and game.wall_hit_sound:
                game.wall_hit_sound.play()
    
    def draw(self, screen):
        pygame.draw.rect(screen, WHITE, self.rect)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Ping Pong")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 74)
        self.small_font = pygame.font.Font(None, 36)
        self.load_sounds()
        self.reset_game()
        self.state = MENU
    
    def load_sounds(self):
        try:
            self.hit_sound = pygame.mixer.Sound(os.path.join('sounds', 'hit.wav'))
            self.game_over_sound = pygame.mixer.Sound(os.path.join('sounds', 'gameover.mp3'))
            self.wall_hit_sound = pygame.mixer.Sound(os.path.join('sounds', 'wallhit.wav'))
            self.select_sound = pygame.mixer.Sound(os.path.join('sounds', 'select.wav'))
        except Exception as e:
            print(f"Ошибка при загрузке звуков: {e}")
            self.hit_sound = None
            self.game_over_sound = None
            self.wall_hit_sound = None
            self.select_sound = None
            
    def play_select_sound(self):
        if self.select_sound:
            self.select_sound.play()
    
    def reset_game(self):
        self.player = Paddle(50, HEIGHT // 2 - PADDLE_HEIGHT // 2)
        self.opponent = Paddle(WIDTH - 50 - PADDLE_WIDTH, HEIGHT // 2 - PADDLE_HEIGHT // 2)
        self.ball = Ball()
        self.player.score = 0
        self.opponent.score = 0
        self.winner = None
    
    def handle_collision(self):
        if self.ball.rect.colliderect(self.player.rect) or self.ball.rect.colliderect(self.opponent.rect):
            self.ball.speed_x *= -1.1
            if self.hit_sound:
                self.hit_sound.play()
            
        if self.ball.rect.left <= 0:
            self.opponent.score += 1
            self.check_game_over()
            self.ball.reset()
        elif self.ball.rect.right >= WIDTH:
            self.player.score += 1
            self.check_game_over()
            self.ball.reset()
    
    def check_game_over(self):
        if self.player.score >= SCORE_LIMIT or self.opponent.score >= SCORE_LIMIT:
            self.winner = "Игрок 1" if self.player.score >= SCORE_LIMIT and self.state == MULTIPLAYER else \
                         "Вы" if self.player.score >= SCORE_LIMIT else \
                         "Игрок 2" if self.opponent.score >= SCORE_LIMIT and self.state == MULTIPLAYER else "Компьютер"
            self.state = GAME_OVER
            if self.game_over_sound:
                self.game_over_sound.play()
    
    def ai_movement(self):
        if self.opponent.rect.centery < self.ball.rect.centery and self.opponent.rect.bottom < HEIGHT:
            self.opponent.rect.y += self.opponent.speed * 0.9
        elif self.opponent.rect.centery > self.ball.rect.centery and self.opponent.rect.top > 0:
            self.opponent.rect.y -= self.opponent.speed * 0.9
    
    def draw_score(self):
        player_text = self.font.render(str(self.player.score), True, WHITE)
        opponent_text = self.font.render(str(self.opponent.score), True, WHITE)
        self.screen.blit(player_text, (WIDTH // 4, 20))
        self.screen.blit(opponent_text, (3 * WIDTH // 4 - 20, 20))
    
    def draw_menu(self):
        self.screen.fill(BLACK)
        title = self.font.render("PING PONG", True, WHITE)
        single_text = self.small_font.render("1. Одиночная игра (Нажмите 1)", True, WHITE)
        multi_text = self.small_font.render("2. Два игрока (Нажмите 2)", True, WHITE)
        quit_text = self.small_font.render("Q. Выход из игры (Нажмите Q)", True, WHITE)
        
        self.screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 100))
        self.screen.blit(single_text, (WIDTH // 2 - single_text.get_width() // 2, 250))
        self.screen.blit(multi_text, (WIDTH // 2 - multi_text.get_width() // 2, 300))
        self.screen.blit(quit_text, (WIDTH // 2 - quit_text.get_width() // 2, 350))
    
    def draw_game_over(self):
        self.screen.fill(BLACK)
        game_over = self.font.render("Игра окончена", True, WHITE)
        winner_text = self.font.render(f"{self.winner} Выиграл(и)!", True, WHITE)
        restart_text = self.small_font.render("Нажмите R чтобы вернутся в главное меню", True, WHITE)
        
        self.screen.blit(game_over, (WIDTH // 2 - game_over.get_width() // 2, 150))
        self.screen.blit(winner_text, (WIDTH // 2 - winner_text.get_width() // 2, 250))
        self.screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, 350))
    
    def run(self):
        running = True
        while running:
            self.screen.fill(BLACK)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        running = False
                    
                    if self.state == MENU:
                        if event.key == pygame.K_1:
                            self.play_select_sound()
                            self.state = SINGLE_PLAYER
                            self.reset_game()
                        elif event.key == pygame.K_2:
                            self.play_select_sound()
                            self.state = MULTIPLAYER
                            self.reset_game()
                    
                    if event.key == pygame.K_r and self.state == GAME_OVER:
                        self.play_select_sound()
                        self.state = MENU
            
            if self.state == MENU:
                self.draw_menu()
            
            elif self.state in (SINGLE_PLAYER, MULTIPLAYER):
                keys = pygame.key.get_pressed()
                if keys[pygame.K_w] and self.player.rect.top > 0:
                    self.player.move(up=True)
                if keys[pygame.K_s] and self.player.rect.bottom < HEIGHT:
                    self.player.move(up=False)
                
                if self.state == SINGLE_PLAYER:
                    self.ai_movement()
                else:
                    if keys[pygame.K_UP] and self.opponent.rect.top > 0:
                        self.opponent.move(up=True)
                    if keys[pygame.K_DOWN] and self.opponent.rect.bottom < HEIGHT:
                        self.opponent.move(up=False)
                
                self.ball.move(self)
                self.handle_collision()
                
                self.player.draw(self.screen)
                self.opponent.draw(self.screen)
                self.ball.draw(self.screen)
                self.draw_score()
                
                for i in range(0, HEIGHT, 30):
                    pygame.draw.rect(self.screen, WHITE, (WIDTH // 2 - 2, i, 4, 15))
            
            elif self.state == GAME_OVER:
                self.draw_game_over()
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
