"""
Connect-4

Juego de conectar 4 hecho en Python.
Consiste en colocar 4 fichas en línea, ya sea horizontal, vertical o diagonal. Se puede jugar
de 2 jugadores a la vez.
"""
import pygame           # Librería principal para crear el juego.
import numpy as np      # Usada para crear la matriz principal del juego.

import time             # Se usa esta librería para pausar el juego una vez terminado.



class Main:
    """
    Clase principal del juego.
    """
    def __init__(self):
        """
        Constructor de la clase.
        Se inicializa pygame, se definen las variables del juego, la configuración, las
        imágenes usadas, y el loop principal.
        """
        pygame.init()

        self.game_variables()
        self.game_settings()

        self.load_assets()

        self.main_loop()
        return
    

    def game_variables(self):
        """
        Esta función define las variables usadas en la lógica del juego.
        Se puede modificar las siguientes variables:
        - CELL_SIZE: Tamaño de las celdas del tablero.
        - ROWS: Cantidad de filas del tablero.
        - COLUMNS: Cantidad de columnas del tablero.
        - PADDING: Espacio entre cada celda del tablero.
        """
        self.running = True
        self.playing = True

        self.CELL_SIZE = 80
        self.ROWS = 6
        self.COLUMNS = 8
        self.PADDING = 10

        self.WIDTH = self.COLUMNS * (self.CELL_SIZE + self.PADDING) + self.PADDING
        self.HEIGHT = self.ROWS * (self.CELL_SIZE + self.PADDING) + self.PADDING

        self.colors = {
            'bg': (30, 30, 30)
        }

        self.board = np.zeros((self.ROWS, self.COLUMNS), dtype = 'int')

        self.player = 1
        self.winner = False
        return
    

    def game_settings(self):
        """
        Se define la configuración del juego.
        """
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.clock = pygame.time.Clock()
        self.winner_font = pygame.font.Font(None, 74)

        pygame.display.set_caption("Connect-4")
        pygame.font.init()
        return


    def load_assets(self):
        """
        Esta función carga las imágenes que se usarán y las transforma de acuerdo con el tamaño de las
        celdas. Además, define las imágenes de las fichas que aún no se posicionan en el tablero, se
        muestran un poco más oscuras que las normales.
        """
        self.image_red = pygame.image.load("assets/disc-red.png").convert_alpha()
        self.image_yellow = pygame.image.load("assets/disc-yellow.png").convert_alpha()
        self.image_red_premove = pygame.image.load("assets/disc-red.png").convert_alpha()
        self.image_yellow_premove = pygame.image.load("assets/disc-yellow.png").convert_alpha()

        self.image_red = pygame.transform.scale(self.image_red, (self.CELL_SIZE, self.CELL_SIZE))
        self.image_yellow = pygame.transform.scale(self.image_yellow, (self.CELL_SIZE, self.CELL_SIZE))
        self.image_red_premove = pygame.transform.scale(self.image_red, (self.CELL_SIZE, self.CELL_SIZE))
        self.image_yellow_premove = pygame.transform.scale(self.image_yellow, (self.CELL_SIZE, self.CELL_SIZE))

        self.image_red_premove.set_alpha(50)
        self.image_yellow_premove.set_alpha(50)
        return
    

    def main_loop(self):
        """
        Loop principal del juego.
        """
        while self.running:
        
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    
                if event.type == pygame.MOUSEBUTTONDOWN and self.playing:
                    if event.button == 1:
                        x, y = pygame.mouse.get_pos()
                        self.set_circle(x, y)
                
                if event.type == pygame.MOUSEBUTTONDOWN and not self.playing:
                    if event.button == 1:
                        time.sleep(1)
                        self.reset_game()
            
            if self.playing:
                self.refresh_screen()
                
                
            
        
        pygame.quit()
        return
    

    def refresh_screen(self):
        """
        Esta función actualiza la pantalla del juego 60 veces por segundo.
        """
        x, y = pygame.mouse.get_pos()

        self.screen.fill((0, 0, 0))
        
        self.draw_board()
        self.premove_circle(x, y)

        pygame.display.flip()
        self.clock.tick(60)
        return
    

    def draw_board(self):
        """
        Esta función crea el tablero de juego.
        Depende de la variable self.board, la cual es una matriz de numpy que contiene la posición de los discos de cada jugador.
        """
        pygame.draw.rect(self.screen, self.colors['bg'], (0, 0, self.WIDTH, self.HEIGHT))
        for row in range(self.ROWS):
            for col in range(self.COLUMNS):
                if self.board[row, col] == 1:
                    self.screen.blit(self.image_red, (col * (self.CELL_SIZE + self.PADDING) + self.PADDING,
                                                       row * (self.CELL_SIZE + self.PADDING) + self.PADDING))
                elif self.board[row, col] == 2:
                    self.screen.blit(self.image_yellow, (col * (self.CELL_SIZE + self.PADDING) + self.PADDING,
                                                          row * (self.CELL_SIZE + self.PADDING) + self.PADDING))
                else:
                    pygame.draw.circle(
                        self.screen,
                        (0, 0, 0),
                        (col * (self.CELL_SIZE + self.PADDING) + self.PADDING + self.CELL_SIZE // 2,
                        row * (self.CELL_SIZE + self.PADDING) + self.PADDING + self.CELL_SIZE // 2),
                        self.CELL_SIZE // 2)
        return
    

    def premove_circle(self, x, y):
        """
        Esta función muestra la previsualización de la ficha que se va a colocar en el tablero.
        Depende de la posición del mouse y del jugador actual.
        """
        try:
            col = x // (self.CELL_SIZE + self.PADDING)
            for row in range(self.ROWS - 1, -1, -1):
                if self.board[row, col] == 0:
                    if self.player == 1:
                        self.screen.blit(self.image_red_premove, (col * (self.CELL_SIZE + self.PADDING) + self.PADDING,
                                                                row * (self.CELL_SIZE + self.PADDING) + self.PADDING))
                    else:
                        self.screen.blit(self.image_yellow_premove, (col * (self.CELL_SIZE + self.PADDING) + self.PADDING,
                                                                    row * (self.CELL_SIZE + self.PADDING) + self.PADDING))
                    break
        except IndexError:
            pass
        return
    

    def set_circle(self, x, y):
        """
        Esta función cambia la posición en la matriz del tablero. Una vez se hace click, se coloca la
        ficha del jugador correspondiente y se cambia el jugador actual.
        """
        col = x // (self.CELL_SIZE + self.PADDING)
        for row in range(self.ROWS - 1, -1, -1):
            if self.board[row, col] == 0:
                self.board[row, col] = self.player
                if self.check_winner():
                    self.game_winner()

                self.player = 1 if self.player == 2 else 2
                break
        
        return
    

    def check_winner(self):
        """
        Cada vez que se hace click se verifica si hay un ganador. Si lo hay, se termina el juego.
        Si no hay ganador, se sigue jugando.
        """
        # Check horizontal
        for row in range(self.ROWS):
            for col in range(self.COLUMNS - 3):
                if (self.board[row, col] == self.player and
                    self.board[row, col + 1] == self.player and
                    self.board[row, col + 2] == self.player and
                    self.board[row, col + 3] == self.player):
                    self.winner = True
                    return True
        
        # Check vertical
        for col in range(self.COLUMNS):
            for row in range(self.ROWS - 3):
                if (self.board[row, col] == self.player and
                    self.board[row + 1, col] == self.player and
                    self.board[row + 2, col] == self.player and
                    self.board[row + 3, col] == self.player):
                    self.winner = True
                    return True
        
        # Check diagonal
        for row in range(self.ROWS - 3):
            for col in range(self.COLUMNS - 3):
                if (self.board[row, col] == self.player and
                    self.board[row + 1, col + 1] == self.player and
                    self.board[row + 2, col + 2] == self.player and
                    self.board[row + 3, col + 3] == self.player):
                    self.winner = True
                    return True
        return False
    

    def game_winner(self):
        """
        Esta función se activa una vez hay un ganador en el tablero. Muestra el mensaje y detiene el juego.
        """
        self.playing = False

        winner = self.player
        if winner == 1:
            text = self.winner_font.render("Red wins!", True, (255, 0, 0))
            self.screen.blit(text, (self.WIDTH // 2 - text.get_width() // 2, self.HEIGHT // 2 - text.get_height() // 2))
        else:
            text = self.winner_font.render("Yellow wins!", True, (255, 255, 0))
            self.screen.blit(text, (self.WIDTH // 2 - text.get_width() // 2, self.HEIGHT // 2 - text.get_height() // 2))
        
        pygame.display.flip()
        return
    

    def reset_game(self):
        """
        Esta función reinicia el juego una vez se elige al ganador.
        """
        self.playing = True
        self.board.fill(0)
        self.player = 1
        self.winner = False

        self.board = np.zeros((self.ROWS, self.COLUMNS), dtype='int')
        self.screen.fill(self.colors['bg'])
        self.refresh_screen()
        return



if __name__ == '__main__':
    Main()