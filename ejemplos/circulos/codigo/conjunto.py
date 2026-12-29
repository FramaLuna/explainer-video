import epiciclos
import planolineal
import sumavectores
import riemann
import rectanumerica
import koch
import angulocentral
import binomial

def dibuja(avance=0.7):
    vista(-10,10,-6,6)
    epiciclos.epiciclos(-7,2,0.61,avance)
    planolineal.planolineal(-2,2,0.61,avance)
    sumavectores.sumavectores(2,2,0.61,avance)
    riemann.riemann(5.35,2,0.61,avance)
    rectanumerica.rectanumerica(-7,-3,0.61,avance)
    koch.koch(-2,-3,0.61,avance)
    angulocentral.angulocentral(3,-3,0.61,avance)
    binomial.binomial(7,-3,0.61,avance)