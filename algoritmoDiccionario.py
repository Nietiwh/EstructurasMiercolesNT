#Manual basico para manipular diccionarios en Python

#1. Crear un diccionario

estudiante={}

#2. Poblar(llenar) un diccionario 

estudiante["id"]=78978
estudiante["nombre"]="Maria Fernanda Herrera"
estudiante["identificacion"]="42144543"
estudiante["telefono"]="3133332488"
estudiante["correo"]="nietiwh@gmail.com"
estudiante["promedio"]=3.5
estudiante["esBecado"]=False

#Se esta utilizando una sola variable "estudiante"

#En python se utilizan los ciclos(for-while) para automatizar el llenado de un diccionario, 
#para repetir el ciclo

#3 CICLOS: 
#While: 
'''   while(condicion){
       Bloque
             } '''

#En Python no se pone los {} para definir el bloque dentro del ciclo While 
# los corchetes los define la tabulacion
#lo mas importante en los ciclos para python es la condicion

'''while(condicion):
#    print("hola") '''

''' contador=1
while(contador<=10):
    print(contador)
    contador += 1 '''

#Ciclo FOR en Python en parentesis se pone la condicion de donde inicia, hasta donde llega 
#y el ultimo parametro es de cuanto en cuanto va el for range(0,10,2)

for contador in range(0,10,2):
    print(contador)

#En python la palabra contador se reemplaza por un guion bajo

'''for _ in range(0,10,2):
    print(contador)'''