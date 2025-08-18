import pygame
import constantes

def perdido(ventana):
    ventana.fill(constantes.color_fondo)
    titulo = constantes.fuente_titulo.render("¡PERDISTE!", True, (255,0,0))
    texto = constantes.fuente_ui.render("ENTER: Volver al menú", True, (200,200,200))
    ventana.blit(titulo, titulo.get_rect(center=(constantes.width//2, constantes.height//3)))
    ventana.blit(texto, texto.get_rect(center=(constantes.width//2, constantes.height//2)))
    pygame.display.update()
