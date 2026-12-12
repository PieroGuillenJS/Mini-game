import pygame

pygame.init()

ventana = pygame.display.set_mode((800, 600)) #tamaño de la ventana
pygame.display.set_caption("Ping Pong") #título de la ventana

reloj = pygame.time.Clock() #reloj para controlar la velocidad de la pantalla
ejecutando = True

while ejecutando:
    for evento in pygame.event.get(): #recibe los eventos de la ventana
        if evento.type == pygame.QUIT:
            ejecutando = False

    ventana.fill((34, 139, 84)) #rellena la ventana con un color de fondo
    #los parametros son: pygame.draw."forma" ("superficie", ("color"), (posición), "grosor"
    #donde superficies es la variable que llamamos ventana, que puede tener otro nombre pero debemos llamarlo igual en todos los lugares donde lo usemos, si cambiamos el nombre de 
    # la variable, debemos cambiarlo en todos los lugares donde lo usemos, si no lo hacemos, nos dará error
    
    # color es una tupla con los valores RGB, 

    # posición es una tupla con las coordenadas de la forma, van en este orden: (x, y, ancho, alto) para rectángulos y (x1, y1, x2, y2) para líneas
    # en las coordenadas, x empieza desde la izquierda y aumenta hacia la derecha, y empieza desde arriba y aumenta hacia abajo, es decir, el punto (0, 0) está en la esquina superior izquierda de la ventana
    # la esquina inferior izquierda seria (0, 600) y la esquina superior derecha sería (800, 0) y la esquina inferior derecha sería (800, 600)

    # grosor es un número que indica el grosor de la línea, si es 0 o no se pone, se rellena la forma, si es mayor que 0, se dibuja solo el contorno de la forma

    pygame.draw.rect(ventana, (255, 255, 255), (40, 40, 720, 520), 3) #dibuja un rectángulo blanco en la ventana
    pygame.draw.line(ventana, (255, 255, 255), (400, 40), (400, 560), 3) #dibuja una línea blanca en el centro de la ventana,

    #otras formas que podemos dibujar son: pygame.draw.circle(), pygame.draw.ellipse(), pygame.draw.polygon(), pygame.draw.arc(), pygame.draw.aaline(), pygame.draw.aalines(), pygame.draw.line(), pygame.draw.lines()
    #pero en este caso, solo vamos a usar rectángulos y líneas para los jugadores, ya que son las formas que necesitamos para hacer el juego de ping pong
    #luego usaremos un circle para la pelota, pero eso lo haremos más adelante, por ahora solo vamos a dibujar la cancha y los jugadores 

#hasta aqui es la cancha, ahora vamos con los jugadores, que son dos rectángulos que se mueven con las teclas W y S para el jugador 1 y las teclas UP y DOWN para el jugador 2

    pygame.draw.rect(ventana, (255, 255, 255), (60, 250, 15, 100), 0)
    pygame.draw.rect(ventana, (255, 255, 255), (725, 250, 15, 100), 0)

    pygame.draw.rect(ventana, (255, 255, 100), (0, 0, 10, 10), 1)

    pygame.display.flip() #actualiza la ventana
    reloj.tick(60) #controla la velocidad de la pantalla a 60 fps

pygame.quit()