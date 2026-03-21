import time
import pygame
import sys
import random
pygame.font.init()
BLOCK_SIZE = 30
BOARD_WIDTH = 10
BOARD_HEIGHT = 20
move_interval = 0.05
spint_interval = 0.3
# ================================================SETTING===============================================================
SCREEN_WIDTH = BLOCK_SIZE * (BOARD_WIDTH + 7)
SCREEN_HEIGHT = BLOCK_SIZE * BOARD_HEIGHT
score = 0

score_font = pygame.font.SysFont(None, int(BLOCK_SIZE * 1.4))
shapes = {"T_SHAPE": [[0, 1, 0], [1, 1, 1]], "O_SHAPE": [[1, 1], [1, 1]], "L_SHAPE": [[0, 0, 1], [1, 1, 1]], "J_SHAPE": [[1, 0, 0], [1, 1, 1]], "Z_SHAPE": [[1, 1, 0],[0, 1, 1]], "S_SHAPE": [[0, 1, 1], [1, 1, 0]], "I_SHAPE": [[1, 1, 1, 1]]}
next_block = random.choice(list(shapes.keys()))
colors = {'BLACK' : (0,0,0), 'GRAY' : (50,50,50), 'Z_SHAPE':(255,0,0), 'S_SHAPE':(0,255,0), 'J_SHAPE' : (0,0,255), 'O_SHAPE':(255,255,0), 'T_SHAPE':(160,32,240), 'L_SHAPE':(255,165,0), 'I_SHAPE':(0,230,230), 'WHITE':(250,250,250)}
#colors= {'BLACK' : (0,0,0), 'GRAY' : (50,50,50), 'RED':(255,0,0), 'GREEN':(0,255,0), 'BLUE' : (0,0,255), 'YELLOW':(255,255,0), 'PURPLE':(160,32,240), 'ORANGE':(255,165,0), 'WHITE':(200,200,200), 'CYAN':(0,230,230)}
# ================================================TEtroMinO============================================================
"""
class tetromino(x좌표, y좌표, 모양, 색상):
    def init
        밑에서 사용할 변수 저장

    def rotate
        좌우 받은 방향으로 회전
        

    def draw
    tetromino를 맵에다 나타내기
"""

class Tetromino:
    def __init__(self, x, y, shape, color):
        self.x = x
        self.y = y
        self.shape = shape
        self.color = color
    def draw(self, surface):
        for row_idx, row in enumerate(self.shape):
            for cal_idx, cell in enumerate(row):
                if cell:
                    px = (self.x+cal_idx) * BLOCK_SIZE
                    py = (self.y+row_idx) * BLOCK_SIZE
                    rect = pygame.Rect(px, py, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(surface, self.color, rect)
                    pygame.draw.rect(surface, colors['GRAY'], rect,1)
    def rotate(self,key,shape):
        if key == 'right':
            return [list(row) for row in zip(*shape[::-1])]
        else:
            return [list(row) for row in zip(*shape[::-1])]

"""class Game:
    def init
        밑에서 사용할 변수 저장

    def is_valid
        받은 x,y 변동 후 위치로 이동할 수 있는지 확인

    def check_lines
        board에 테트로미노가 있는 위치를 받으면 그 위치에서 가로줄이 채워진 가로줄을 반환

    def lock_piece
        테트로미노를 보드에 고정

    def create_block
        새로운 테트로미노를 보드에 생성

    def 실행
        while문 시작:
            for event in pygame.event.get()으로 이벤트 받기:
                if event.type == pygame.KEYDOWN:
                    if event.key == 누른 키 and self.can_move(변동할 x,y위치정보):
                        tetormino의 위치정보 변화
            pressed를 통해 k.down이 눌리고 있는지 확인
            하강 쿨타임을 줄인다 = 0.1

            if 하강 쿨타임이 지났다면:
                if 더 하강할 수 있는지 확인:
                    하강후 하강 쿨타임을 초기화한다
                else:
                    그 블록을 보드에 고정, 저장
                    보드에 그 위치가 충돌처리가 되게끔 처리
                    현재 보고있는 테트로미노를 변경
                    if check_lines:
                        for line in check_lines:로 없앨 라인을 line에 대입
                            board의 line을 제거후 맨 위에 줄 하나를 추가

            if 위에서 두번째 줄에 블록이 들어왔다면 게임 종료:"""

class Game:

    def __init__(self,screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.last_drop_time = time.time()
        self.last_move_time = time.time()
        self.last_turn_time = time.time()
        self.current = Tetromino(4,0,shapes["J_SHAPE"], colors['J_SHAPE'])
        self.board = [[0]*BOARD_WIDTH for _ in range(BOARD_HEIGHT)]
        self.score = score
    def can_move(self, dx=0, dy=0, shape=None):
        """
        deciding the piece can move
        :param dx: The value to move piece's the x-coordinate
        :param dy: The value to move piece's the y-coordinate
        :param shape: piece'shape
        :return: if can move, return True else False
        """
        shape = shape if shape else self.current.shape
        for r, row in enumerate(shape):
            for c, cell in enumerate(row):
                if cell:
                    nx = self.current.x + c + dx
                    ny = self.current.y + r + dy
                    if nx < 0 or nx >= BOARD_WIDTH:
                        return False
                    if ny < 0 or ny >= BOARD_HEIGHT:
                        return False
                    if self.board[ny][nx]:
                        return False
        return True

    def draw_grid(self):
        for r, row in enumerate(self.board):
            for c, cell in enumerate(row):
                if cell:
                    rect = pygame.Rect(c * BLOCK_SIZE, r * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(self.screen, cell, rect)
                rect = pygame.Rect(c * BLOCK_SIZE, r * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                pygame.draw.rect(self.screen, colors['GRAY'], rect, 1)

    def draw_board(self):
        for r, row in enumerate(self.board):
            for c, cell in enumerate(row):
                if cell:
                    rect = pygame.Rect(r * BLOCK_SIZE, c * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(self.screen, colors[cell], rect)

    def draw_next_block(self):
        pygame.draw.rect(self.screen, colors['WHITE'], pygame.Rect((BOARD_WIDTH + 1) * BLOCK_SIZE, 3 * BLOCK_SIZE, 1, 3 * BLOCK_SIZE))
        pygame.draw.rect(self.screen, colors['WHITE'], pygame.Rect((BOARD_WIDTH + 6) * BLOCK_SIZE, 3 * BLOCK_SIZE, 1, 3 * BLOCK_SIZE))
        pygame.draw.rect(self.screen, colors['WHITE'], pygame.Rect((BOARD_WIDTH + 1) * BLOCK_SIZE, 3 * BLOCK_SIZE, 5 * BLOCK_SIZE, 1))
        pygame.draw.rect(self.screen, colors['WHITE'], pygame.Rect((BOARD_WIDTH + 1) * BLOCK_SIZE, 6 * BLOCK_SIZE, 5 * BLOCK_SIZE, 1))
        for row_idx, row in enumerate(shapes[next_block]):
            for cal_idx, cell in enumerate(row):
                if cell:
                    px = (13.5 - len(shapes[next_block][0])* 0.5 + cal_idx) * BLOCK_SIZE
                    py = (4.5 - len(shapes[next_block])* 0.5 + row_idx) * BLOCK_SIZE
                    rect = pygame.Rect(px, py, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(self.screen, colors[next_block], rect)
                    pygame.draw.rect(self.screen, colors['GRAY'], rect,1)
    def draw(self):
        self.screen.fill(colors['BLACK'])
        self.draw_grid()
        self.current.draw(self.screen)
        self.draw_next_block()
        score_text = score_font.render(f'score: {self.score}', True, colors['WHITE'])
        self.screen.blit(score_text,((BOARD_WIDTH + 1) * BLOCK_SIZE, BLOCK_SIZE))
        pygame.display.flip()

    def create_block(self):
        global next_block
        self.current = Tetromino(4,0,shapes[next_block], colors[next_block])
        next_block = random.choice(list(shapes.keys()))
        pass
    def lock_piece(self):
        shape = self.current.shape
        for r, row in enumerate(shape):
            for c, cell in enumerate(row):
                if cell:
                    px = self.current.x + c
                    py = self.current.y + r
                    self.board[py][px] = self.current.color
        pass
    def check_lines(self):
        remove_lines_list = []
        for i in range(len(self.board)):
            if 0 not in self.board[i]:
                remove_lines_list.append(i)
        return remove_lines_list

    def run(self):
        move_interval = 0.1
        running = True
        while running:
            now = time.time()
            drop_interval = 0.5

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_d and self.can_move(shape = self.current.rotate(key = 'right',shape = self.current.shape)):
                        self.current.shape = self.current.rotate(key='right', shape=self.current.shape)
                    if event.key == pygame.K_a and self.can_move(shape = self.current.rotate(key = 'left',shape = self.current.shape)):
                        self.current.shape = self.current.rotate(key='left', shape=self.current.shape)

            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and self.can_move(dx = -1):
                if now - self.last_move_time >= move_interval:
                    self.current.x -= 1
                    self.last_move_time = now
            if keys[pygame.K_RIGHT] and self.can_move(dx = 1):
                if now - self.last_move_time >= move_interval:
                    self.current.x += 1
                    self.last_move_time = now
            if keys[pygame.K_DOWN]:
                drop_interval = 0.05
            if now - self.last_drop_time >= drop_interval:
                if self.can_move(dy=1):
                    self.current.y += 1
                    self.last_drop_time = now
                else:
                    self.lock_piece()
                    self.create_block()
                    check_lines_list = self.check_lines()
                    if check_lines_list:
                        for i in check_lines_list:
                            self.board.pop(i)
                            self.board.insert(0,[0]*10)
                            self.score += 100
                            print(self.score)
                    if self.board[0] != [0] * BOARD_WIDTH:
                        pygame.quit()
                        sys.exit()

            self.draw()
            self.clock.tick(60)
        pygame.quit()
        sys.exit()

    def outro(self):

# =====================================================reset============================================================
def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Tetris")
    game = Game(screen)
    game.run()


if __name__ == "__main__":
    main()