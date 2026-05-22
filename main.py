
import time 
import csv #Para guardar logs y exportar mediciones 
import serial
import serial.tools.list_ports

# Logica de lectura 
#open COM port serial.Serial()
#send SCPI Commands ser.write()
#read responses ser.readline()


# Preguntamos los puertos disponibles 
puertos = serial.tools.list_ports.comports()

for i, puerto in enumerate(puertos):
   print(f"{i}: {puerto.device} - {puerto.description}")

#Seleccionamos el puerto 
indice = int(input("Seleccione puerto"))

# Tomamos el puerto COM elegido 
com = puertos[indice].device

# Abrimos el serial 
ser = serial.Serial(com, 115200)

print("Conectado a {com}")

ruta = input("Nombre del Archivo : ")

archivo = open (ruta, 'w')

print("Leyendo logs...")


# Función de lectura 
def ask_measurment(ser):
    linea = ser.readline().decode(errors='ignore').strip()
    return linea

# Funcion de guardado

def save_measurment(archivo, linea):
    archivo.write(linea + "\n")
    archivo.flush()



#Primero mando el comando SCPI para preguntar si hay alguna medición 
# Por lo cual seguro quede todo en un bloque While que va a ser la maquina de estado 
#Leemos los datos que nos da la CA 
while True:
    dato = ask_measurment(ser)

    print(dato)

    save_measurment(archivo ,dato)

 
