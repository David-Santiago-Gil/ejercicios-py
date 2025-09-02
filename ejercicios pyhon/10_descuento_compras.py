print("¡Vegetales a la venta!")
print("Limones - Unidad x 15$")
print("Bananos - Unidad x 20$")
print("Piñas - Unidad x 25$")

tom = int(input("¿Cuantos limones llevará?: "))
ceb = int(input("¿Cuantos bananos llevará?: "))
pim = int(input("¿Cuantas piñas llevará?: "))

if tom > 0: 
    tom = tom * 15
    print("El costo de los limones es: ", tom, "$")

if ceb > 0: 
    ceb = ceb * 20
    print("El costo de los bananos es: ", ceb, "$")

if pim > 0: 
    pim = pim * 25
    print("El costo de las piñas es: ", pim, "$")


total = tom + ceb + pim 

if total > 100: 
    print ("Total con descuento es: ")
    total = total - (total *0.10)
    print (total)
else: 
    print("El total neto es: ", total)