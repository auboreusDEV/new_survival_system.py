#Survival System  

# recursos iniciais
energia = 100
oxigenio = 100
temperatura = 36
comida = 100
vida = 100
turno = 0

# sistema precisa:
# sobreviver
# evitar emergências
#manter tudo funcionando

estado= ""
ultimo_estado=""

while vida >0 :
    
    turno += 1
    energia -= 1
    comida -= 1
    oxigenio -= 1
    temperatura -= 1

    if comida ==0:
        print("você está morrendo de fome...")
        vida-=30  
    elif comida >=1 and comida <=30:
        print("procure ingerir alimentos e/ou água")
     
    if energia == 0:
        print("você esta morrendo por falta de energia...")
        vida -= 30
    elif energia >=1 and energia <=30:
        print ("procure descansar, você está ficando sem energia")
        vida -= 10
    
    if oxigenio == 0:
        print("você está morrendo por asfixia...")
        vida -=30
    elif oxigenio >=1 and oxigenio <=30:
        print ("níveis de oxigênio baixando, perigo iminente de asfixia")
        vida -= 10

    if temperatura >= 39:
        print ("sua temperatura está elevada, e recomendado se esfriar")
        vida -=10  
    if temperatura <=30:
        print("risco de hipotermia iminente, procure se aquecer imediatamente")
        vida -=10
    elif temperatura <=33 and temperatura >30:
        print("temperatura baixando, tente se aquecer em breve")
        vida -= 5
    
    if vida <=0:
        estado = "morto"
    elif vida <= 10:
        estado ="crítico!" 
    elif vida <= 30 and vida >10:
        estado ="urgência!"
    elif vida <= 50 and vida >30:
        estado= "ferimento grave"    
    elif vida <= 90 and vida >50:
        estado = "machucado"
    elif vida >90:
        estado = "normal"
   
    if estado != ultimo_estado:
        print("NOVO ESTADO:", estado)
        ultimo_estado = estado
        

    print("==============================")
    print("Seja Bem Vindo, Jogador")
    print("turno= ", turno)
    print("energia: ", energia)
    print("oxigênio: ", oxigenio)
    print("temperatura: ", temperatura)
    print ("comida: ", comida)
    print ("vida: ",vida)
    print("estado= ", estado)
    print("==============================")