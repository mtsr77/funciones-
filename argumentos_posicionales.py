""" 
    son argumentos que pasan a un funcion en el mismo orden
"""
def pagar(producto, cantidad, precio, forma_pago): 
    total_pago = int(precio) * int(cantidad)
    print(f'{producto} --- {precio} x {cantidad} = ${total_pago}')
    print(f'forma de pago : {forma_pago}')
    
# llamar funcion con argumentos posicionales 
pagar('coca cola 3 lts', 2, 2800, 'efectivo')