import ship
import truck
def draw(count=0,oil=0):
    view(0,24,0,12)
    rect(0,0,24,1.2,color="#1c4967")
    ship.ship(2,1.2,20,0)
    rect(4.1,1.95,15.7*oil,0.88,color="#142539",alpha=oil)
    text(12,2.38,("PETRÓLEO" if language == "es" else "OIL"),size=42,alpha=oil)
    for i in range(58):
        with move(0,3*(1-smooth(phase(count,i-4,i+1)))), opacity(phase(count,i-4,i-3)):
            truck.container(7+i%12*1.15,4.1+int(i/12)*0.61,1.08)
    text(13.6,9.4,str(int(count)),size=145,color="#ffb047")
    text(13.6,8,("contenedores" if language == "es" else "containers"),size=48)
    if count>=58:
        text(13.6,11.1,("35 pies cada uno" if language == "es" else "35 feet each"),size=42,color="#abcedc",alpha=1-oil)
