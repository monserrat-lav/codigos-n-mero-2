# Creamos una lista vasíca para ir guardando las tareas de la casa
lista_de_tareas = []
print("--- Mi organizador de Tareas---")
print("Escribe una tarea y presiona Enter. Cuanto termines, escribe la palabra")
# Este bucle se repite hasta que el usuario elija terminar
while True:
    nueva_tarea = input("Introduce una nueva tarea:")
    # .lower() hace que funcione aunque escribas 'SALIR' en  mayúsculas
    if nueva_tarea.lower()  == 'salir':
        break # Esto rompe el bucle y deja de pedir tareas
    else:
        # .oppend() toma lo que escribiste y lo mete dentro de la Lista
        lista_de_tareas.append(nueva_tarea)
        print(f"¡'{nueva_tarea}' se guardo con éxito!")
# Al terminar el bucle mostramos las tareas acumuladas en la pantalla
print("--- Tus tareas para hoy son: ---")
for tarea in lista_de_tareas:
    print(f"- {tarea}")