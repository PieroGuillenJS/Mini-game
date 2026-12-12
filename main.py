import pygame

pygame.init()

ventana = pygame.display.set_mode((800, 600)) #tamaño de la ventana
pygame.display.set_caption("Ping Pong") #título de la ventana

reloj = pygame.time.Clock() #reloj para controlar la velocidad de la pantalla
ejecutando = True

#ahora vamos con los jugadores, que son dos rectángulos que se mueven con las teclas W y S para el jugador 1 y las teclas UP y DOWN para el jugador 2

jugador1_y = 250
jugador2_y = 250

#ahora que tenemos los jugadores y su logica, vamos con la pelota :D

pelota_x = 400
pelota_y = 300
radio_pelota = 10
pelota_velocidad_y = 4
pelota_velocidad_x = 4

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

    #pygame.draw.rect(ventana, (255, 255, 255), (60, 250, 15, 100), 0)
    #pygame.draw.rect(ventana, (255, 255, 255), (725, 250, 15, 100), 0)
    
    #ya que tenemos los jugadores dibujados, ahora vamos a hacer que se muevan con las teclas W y S para el jugador 1 y las teclas UP y DOWN para el jugador 2, por ende, vamos a cambiar uno de los antiguos parametros, para ser mas especificos
    #el parametro de la posicion y, es decir el segundo parametror de 4 de la tupla, que es la posicion en el eje y del rectangulo, para que el jugador suba y baje con las teclas repectivas
    #la razon de que sea una variable es para que podamos cambiar constantemente el valor sin la nececidad de re ingresarlo con numeros de manera constante, para ello, ahora vamos a crear la logica de las teclas

    teclas = pygame.key.get_pressed() #pygame.key.get_pressed() es basicamente una funcion que esta atenta a lo que apretemos en el teclado para guardarlo de manera temporal en la variable teclas, si lo mantenemos presionado, la
                                    #variable teclas va a seguir guardando el valor de la tecla que estamos presionando, y si la soltamos, la variable teclas va a dejar de 
                                    # guardar el valor de la tecla que estabamos presionando, es decir, que si mantenemos presionada una tecla, la variable teclas va a seguir guardando el valor de esa tecla hasta que la soltemos
                                    # esto puede guardar mas de un valor al mismo tiempo, es decir, teclas es un array que modifica sus valores y dimensiones de manera constante 

    if teclas[pygame.K_w]:
        jugador1_y -= 5

    if teclas[pygame.K_s]:
        jugador1_y += 5


    if teclas[pygame.K_UP]:
        jugador2_y -= 5

    if teclas[pygame.K_DOWN]:
        jugador2_y += 5

    # ahora, definimos los limites de movimiento de los jugadores, para que no salgan de la cancha, este limite es en realidad sensillo de calcular, ya que solamente debemos de copiar el limite de la cancha, que es de 
    # 40 a 460, y ponerlo en una funcion que se llama max y min, que nos va a permitir limitar el movimiento de los jugadores, para que no salgan de la cancha
    jugador1_y = max(40, min(jugador1_y, 460))
    jugador2_y = max(40, min(jugador2_y, 460))
    # debido a la peculiar manera de pygame de trabajar con las coordenadas, el limite superior es 40 y el inferior es de 460, para escibir los limites es con la siguiente notacion:
    # max ("valor maximo osea el techo", min ("valor", "valor")) donde min es la zona mas baja que puede alcanzar el recangulo, por que no poner enves de 460 ponemos 560 que es el limite inferior del rectangulo?
    # la razon de esto se debe a la dimencion del rectangulo de los jugadores, ya que su altura es 100, hay que sumar 100 al limite inferior que puede alcanzar el jugador, si pusieramos 560, el jugador se saldria de la cancha, 
    # por eso ponemos 460

    #ahora que ya tenemos la logica de las teclas, ahora si vamos a re dibujar los jugadores con los nuevos parametros de posicion para que puedan subir y bajar con sus respectivas teclas
    pygame.draw.rect(ventana, (255, 255, 255), (60, jugador1_y, 15, 100), 0)
    pygame.draw.rect(ventana, (255, 255, 255), (725, jugador2_y, 15, 100), 0)

    #ya que terminamos con los jugadores, vamos con la pelota y su movimiento

    #primero vamos con el eje y

    pelota_y += pelota_velocidad_y #agregamos la velocidad para que la pelota se mueva para abajo y arriba

    if pelota_y <= 50 or pelota_y >= 550:
        pelota_velocidad_y *= -1 #en caso que llegue la pelota a un borde, la pelota invierte su velocidad, por ende tambien invierte su direccion

    #ahora vamos con el eje x

    pelota_x += pelota_velocidad_x
    if pelota_x <= 50 or pelota_x >= 750:
        pelota_velocidad_x *= -1

    pygame.draw.circle(ventana, (255, 255, 255), (pelota_x, pelota_y), radio_pelota, 0)
    # para circle, los parametros son ("superficie", ("tupla de 3 elementos de color"), ("tupla de 2 elementos de posicion"), "radio", "grosor") donde el grosor es opcional, si no se pone, se rellena el circulo, 
    # si se pone un valor mayor a 0, se dibuja solo el contorno del circulo

    pygame.display.flip() #actualiza la ventana
    reloj.tick(60) #controla la velocidad de la pantalla a 60 fps

pygame.quit()