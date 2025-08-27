
productos = [("teclado", 100, 30), ("laptop", 1200, 5), ("mouse", 25, 30)]

def max_valor(productos): 
    return max(productos, key = lambda x : x[1]) # key se utiliza para que parte del elemento se va a comparar, en este caso el elemento 1

mas_caro = max_valor(productos)
print(mas_caro) 

#lambda crea funciones pequeñas y rápidas sin necesidad de darles un nombre.
#Se usan para operaciones simples que solo necesitan una línea.
#Se llaman “anónimas” porque no tienen nombre como las funciones normales (def).