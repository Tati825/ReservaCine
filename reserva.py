asientos = [[0 for c in range(4)] for f in range(3)]
print("La sala se encuentra así, los asientos reservados tienen un '1':")
for f in asientos:
    print(f)
filaSolicitada = int(input("Ingrese la fila del asiento deseado (0-2): "))
columSolicitada = int(input("Ingrese la columna del asiento deseado (0-3): "))
if 0 <= filaSolicitada < 3 and 0 <= columSolicitada < 4:
    asientos[filaSolicitada][columSolicitada] = 1
else:
    print("Asiento no válido, no se ha reservado el asiento.")
print("\nSala actualizada:")
for f in asientos:
    for j in f:
        print(j, end=" ")
    print()
