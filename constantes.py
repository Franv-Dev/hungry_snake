import pygame

# dimensiones pantalla
width, height = 800, 600

# dimensiones personaje
alto_personaje, ancho_personaje = 40, 40

# colores
color_amarillo = (255,255,0)
color_rojo = (255,0,0)
color_azul = (0,0,255)
color_fondo = (0,0,20)

# fps y velocidad
fps = 60
velocidad = 5
scala_personaje = 0.8

# FUENTES 
pygame.font.init()   # inicializar módulo de fuentes
fuente_titulo = pygame.font.SysFont(None, 72)
fuente_ui     = pygame.font.SysFont(None, 36)
