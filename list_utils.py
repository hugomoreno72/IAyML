def find_one(list, needle):
    """
    Devuelve True si encuentra 1 o mas ocurrencias de needle en list
    """
    
    """
    #inicializamos el bool que representa la condicion de haber encontrado o no y también el indice
    found = False
    index = 0
    #mientras no encontramos o hayamos terminado con la lista
    while not found and index < len(list):
    #miramos a ver si esta en la posicion actual y actualizamos la condicion
        if needle == list[index]:
            found = True
    #avanzamos al siguiente elemento
        index += 1
    #devolvemos si hemos encontrado o no
    return found
    """
    return find_n(list, needle, 1)

def find_n(list, needle, n):
    """
    Devuelve True si en list hay n o mas ocurrencias de needle
    False si hay menos o si n < 0
    """
    # Si n >= 0 ....
    if n >= 0:
    # Inicializamos el indice y el contador
        index = 0
        count = 0
    # mientras no hayamos encontrado al elemento n veces o no hayamos terminado la lista..
        while count < n and index < len(list):
        # si lo encontramos, actualizamos el contador
            if needle == list[index]:
                count += 1
        # avanzamos al siguiente elemento
            index += 1
    # devolvemos el resultado de comparar contador con n
        return count >= n
    else:
        return False

def find_streak(list, needle, n):
    """
    Devuelve True si en list hay n o más needles seguidos y False para el resto de casos
    """
    # si n >= 0
    if n >= 0:
        # inicializo el indice, el contador y el indicador de racha
        index = 0
        count = 0
        streak = False
        # Mientras no haya encontrado a n seguidos y la lista no se haya acabado...
        while count < n and index < len(list):
            # si lo encuentro, activo el indicador de rachas y actualizo el contador
            if needle == list[index]:
                streak = True
                count += 1
            else:
                # si no lo encuentro, desactivo el indicador de racha y pongo a cero el contador
                streak = False
                count = 0
            # avanzo al siguiente elemento
            index += 1
        # devolvemos el resultado de comparar el contador con n, siempre y cuando estemos en racha
        return count  >= n and streak 
    else:
        # para valores de n < 0, no tiene sentido
        return False

    