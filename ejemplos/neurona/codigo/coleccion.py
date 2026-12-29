import neurona
import poro
import membrana
import celula
import adn
import molecula
import virion
import brote
import poblacion
import planeta

def dibuja(indice=0):
    vista(-10,10,-5,5)
    if indice==0:
        neurona.neurona(0.5,0,0.9)
    if indice==1:
        camara(15,14,10,abertura=35)
        poro.poro(0.25,0,0,0.8)
    if indice==2:
        membrana.membrana(0.5,0,0.9)
    if indice==3:
        celula.celula(0.5,0,0.9)
    if indice==4:
        adn.adn(0.5,0,0.9)
    if indice==5:
        camara(15,14,5,abertura=35)
        molecula.molecula(0.25,0,0,0.8)
    if indice==6:
        virion.virion(0.5,0,0.9)
    if indice==7:
        brote.brote(0.5,0,0.9)
    if indice==8:
        poblacion.poblacion(0.5,0,0.9)
    if indice==9:
        planeta.planeta(0.5,0,0.9)