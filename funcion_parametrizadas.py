"""
son funciones que aceptan uno o mas
parametros como entrada
"""
"""un parametro es una variable dentro de la funcion
y sirve para recibir datos
"""
 
def saludar(nombre, apellido):
    print('----------')
    print(f'buenas tardes {nombre} - {apellido}!')
    
# llamar a la funcion
""" cuando llamamos al funcion pasamos argumentos (valores) 
    que vienen de las variables y estos se asignan a los
    parametros
"""
nombre = input('ingrese su nombre : ')
apellido = input('ingrese su apellido : ')
saludar(nombre, apellido)