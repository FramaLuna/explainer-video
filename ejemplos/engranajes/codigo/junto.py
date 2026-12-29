import engranaje
import resorte
import pendulo
import polea
import circuito
import onda
import gas
import campo
import lente
import piston
def dibuja(avance=0):
    vista(-10,10,-6,6)
    engranaje.rueda(-8,3,1,12,360*avance)
    resorte.bobina(-5,3,4,0.5)
    pendulo.pendulo(1,4,2)
    polea.polea(4,4,0.6)
    onda.onda(6,3,3,0.6)
    gas.gas(-9,-4,4,2)
    campo.campo(-2,-3,1)
    lente.lente(3,-3,1,1.5)
    circuito.circuito(0,0,1,avance)
    piston.piston(8,-4,0.6,avance)
