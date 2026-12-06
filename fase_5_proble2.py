#  Andrea Sanchez Ricaurte 
#  Ingenieria en Inteligencia Artificial y Ciencia de Datos  #
# grupo 948 #  

# Problema 2 #

# 1. Matriz del menu : [ Nombre del Producto, Categoria,Precio Base ]

menu = [

    ["Cazuela de Mariscos","Platos Fuertes",32000],
    [" Bandeja Paisa","Platos fuertes", 38000],
    [" Arepita con hogao","Entradas",12000],
    ["Mojito","Bibidas", 9000],
    ["Leche asada","Postres",15000],
    ["Sancocho de Gallina","Platos fuertes",24000]

]

    
# configuracion de la promocion  #

CATEGORIA_OBJETIVO =   "Platos Fuertes"
UMBRAL_PRECIO = 25000
PORCENTANJE_DESCUENTO = 0.15


# 2.Modulo funcion para calcular el precio final  #

def calcular_precio_final(
        producto: list,
        categoria_objetivo: str = CATEGORIA_OBJETIVO,
        umbral: float = UMBRAL_PRECIO,
        descuento: float =PORCENTANJE_DESCUENTO,
) -> float:
    _, categoria,precio_base = producto

    if categoria == categoria_objetivo and precio_base > umbral:
        return round (precio_base *(1 - descuento), 2)

    return float(precio_base)


#  3. Ejecucion y salida de resultados #

def mostrar_menu_con_promocion (matriz_menu: list) -> None:
    print(f"promocion: {int(PORCENTANJE_DESCUENTO *100)} % de descuento  en '{CATEGORIA_OBJETIVO}'con precio base > ${UMBRAL_PRECIO:,.0f}")
    print("-" * 68)
    print(f"{'producto':<24} | {'precio base' :>12} | {'precio final' :>12}")
    print("-" *68)

    for producto in matriz_menu:
        nombre,_, precio_base = producto
        precio_final=calcular_precio_final(producto)
        print (f"{nombre:>24}| ${precio_base:>11,.0f} | ${precio_final:>11,.0f}")

if __name__ == "__main__":
    mostrar_menu_con_promocion(menu)








    

                                                          


                                                          



    

    
       
       






