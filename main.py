import copy
import sys
import pygame
import random
import numpy as np
from values import*
pygame.init()
screen = pygame.display.set_mode((width , height))
pygame.display.set_caption("TIC TAC TOE GAME")
screen.fill(bg_color)
class Board:
    def __init__(self):
        self.squares = np.zeros((rows,cols)) #putting zeros to all boxes
        self.empty_sqrs = self.squares
        self.marked_sqrs = 0
    def final_state(self , show = False):#this funcion used to game finished line
        for col in range (cols):#vertical line
            if self.squares[0][col] == self.squares[1][col] == self.squares[2][col] != 0:
                if show:
                    color=circ_color if self.squares[1][col] == 2 else cross_color
                    ipos = ( col * sqsize + sqsize // 2 , 20)
                    fpos = ( col * sqsize + sqsize // 2 , height - 20)
                    pygame.draw.line(screen,color,ipos,fpos,line_width)
                return self.squares[0][col]
        for row in range (rows):#horizontal line
            if self.squares[row][0]==self.squares[row][1]==self.squares[row][2]!=0:
                if show:
                    color=circ_color if self.squares[row][0]==2 else cross_color
                    ipos=(20, row * sqsize + sqsize // 2)
                    fpos=(width-20, row * sqsize + sqsize // 2)
                    pygame.draw.line(screen,color,ipos,fpos,line_width)
                return self.squares[row][0]
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:#dec diagonal line
            if show:
                color = circ_color if self.squares[1][1] == 2 else cross_color
                ipos = (20, 20)
                fpos = (width - 20, height-20)
                pygame.draw.line(screen, color, ipos, fpos, cross_width)
            return self.squares[1][1]
        if self.squares[2][0] == self.squares[1][1] == self.squares[0][2] != 0:#asc diagonal line
            if show:
                color = circ_color if self.squares[1][1] == 2 else cross_color
                ipos = (20, height-20)
                fpos = (width - 20,20)
                pygame.draw.line(screen, color, ipos, fpos, cross_width)
            return self.squares[1][1]
        return 0 # no wins
    def mark_sqr(self,row,col,player):#Insert 1 to the  square clicking squares
        self.squares[row][col]=player
        self.marked_sqrs += 1
    def empty_sqr(self,row,col):#All square will be zeroes
        return self.squares[row][col] == 0
    def get_empty_sqrs(self):#exist empty squares
        empty_sqrs=[]
        for row in range(rows):
            for col in range(cols):
                 if self.empty_sqr(row,col):
                    empty_sqrs.append( (row,col) )#fill remaining empty squares
        return empty_sqrs
    def isfull(self):#The maximum squares size 9
        return self.marked_sqrs==9
    def isempty(self):
        return self.marked_sqrs==0
class Ai:
    def __init__( self , level = 1 , player = 2):
        self.level = level
        self.player = player
    def rnd( self , board ):# random moves
        empty_sqrs = board.get_empty_sqrs()
        idx = random.randrange(0,len(empty_sqrs))
        return empty_sqrs[idx]
    def minimax(self,board,maximizing):#minimax algorithm move
        case = board.final_state()
        if case == 1:
            return 1 , None
        if case == 2:
            return -1 , None
        elif board.isfull():
            return 0 , None
        if maximizing:# Ai tries to maximize the score
            max_eval = -100
            best_move = None
            empty_sqrs = board.get_empty_sqrs()
            for (row,col) in empty_sqrs:
                temp_board = copy.deepcopy(board)#take copy the board for make decesion
                temp_board.mark_sqr( row , col , 1)
                eval = self.minimax(temp_board,False)[0]
                if eval > max_eval:
                    max_eval = eval
                    best_move = (row,col)
            return max_eval,best_move
        elif not maximizing:
            min_eval = 100
            best_move = None
            empty_sqrs = board.get_empty_sqrs()
            for (row,col) in empty_sqrs:
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row,col,self.player)
                eval = self.minimax(temp_board,True)[0]
                if eval<min_eval:
                    min_eval = eval
                    best_move = (row,col)
            return min_eval,best_move
    def eval(self,main_board):
        if self.level == 0:#random moves perform
            eval = 'random'
            move = self.rnd(main_board)
        else:#minimax algorithm moves perform
            eval,move = self.minimax(main_board,False)
        print(f'Ai takes moves at position:{move}with an eval form of:{eval}')
        return  move
class Game:
    def __init__(self):
        self.board = Board()
        self.ai = Ai()
        self.player = 1
        self.gamemode = 'ai'
        self.running = True
        self.show_lines()
    def show_lines(self):#background lines
        screen.fill(bg_color)
        pygame.draw.line(screen,line_color,(sqsize,0),(sqsize,height),line_width)#vertical
        pygame.draw.line(screen, line_color, (width-sqsize, 0), (width-sqsize,height), line_width)
        pygame.draw.line(screen, line_color, (0,sqsize), (width,sqsize), line_width)
        pygame.draw.line(screen, line_color, (0,height-sqsize), (width, height-sqsize), line_width)
    def draw_fig(self,row,col):
        if self.player == 1:
            #x mark one line
            start_desc=(col * sqsize + offset , row * sqsize + offset)
            end_desc = (col * sqsize + sqsize - offset, row * sqsize + sqsize - offset)
            pygame.draw.line(screen,cross_color,start_desc,end_desc,cross_width)
            start_asc = (col * sqsize + offset, row * sqsize + sqsize  - offset)
            end_asc = (col * sqsize + sqsize - offset, row * sqsize + offset)
            pygame.draw.line(screen, cross_color, start_asc, end_asc, cross_width)
        elif self.player == 2:
            center=(col*sqsize+sqsize//2,row*sqsize+sqsize//2)
            pygame.draw.circle(screen,circ_color,center,radius,circ_width)
    def make_move(self,row,col):
        self.board.mark_sqr(row,col,self.player)
        self.draw_fig(row,col)
        self.next_turn()
    def change_gamemode(self):
        self.gamemode= 'ai' if self.gamemode=='pvp' else 'pvp'
    def next_turn(self):
        self.player=self.player % 2 + 1
    def isover(self):
        return self.board.final_state(show=True) !=0 or self.board.isfull()
    def reset(self):
        self.__init__()
def main():
    game = Game()
    board = game.board
    ai = game.ai
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_g:
                    game.change_gamemode()
                if event.key == pygame.K_r:#if press r key game will reset
                    game.reset()
                    board = game.board
                    ai = game.ai
                if event.key == pygame.K_0:
                    ai.level = 0
                if event.key == pygame.K_1:
                    ai.level = 1

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                row = pos[1]//sqsize
                col = pos[0]//sqsize
                if board.empty_sqr( row , col ) and game.running:
                    game.make_move(row , col)
                    if game.isover():
                        game.running = False
        if game.gamemode == 'ai' and game.player == ai.player and game.running:
            pygame.display.update()
            row,col = ai.eval(board)
            game.make_move( row , col )
            if game.isover():
                game.running = False
        pygame.display.update()
main() #executes main function