def AgregarProducto(nombre, marca, precio):
    producto = f'{nombre} {marca} ${precio}'
    print(f'se agregado {producto} al inventario')
    
    # llamamos la funcion argumentos(valores)
    AgregarProducto('teclado', 'microsoft', 22500)
    AgregarProducto('mouse', 'hp', 15900)
    AgregarProducto('monitor', 'asus', 189000)