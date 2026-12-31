import world
import route
def draw(progress=0,days=0):
    view(-109,-57,19,45)
    with clip([(-109,19),(-57,19),(-57,45),(-109,45)]):
        world.world(0,0,360,"#396d71")
    for j in range(20,46,5):
        line(-109,j,-57,j,color="#87b3c8",alpha=0.15,width=2)
    for i in range(-105,-56,5):
        line(i,19,i,45,color="#87b3c8",alpha=0.15,width=2)
    text(-94,39,("ESTADOS UNIDOS" if language == "es" else "UNITED STATES"),size=38,color="#95d9cb")
    text(-66,31,("Atlántico" if language == "es" else "Atlantic"),size=40,color="#7499bc")
    route.route(0,0,1,[-74.15,40.68,-73.4,40,-73,36,-76.8,31,-79,26,-80.4,24.1,-82,23.7,-86,25,-92,27,-94.7,29,-95.3,29.75],progress,9)
    for x,y in [(-74.15,40.68),(-95.3,29.75)]:
        circle(x,y,0.37,color="#ffb045",glow=14)
    text(-68.2,41.6,"Newark",size=55)
    text(-96,31.5,"Houston",size=55)
    text(-66.5,24,("5 días" if language == "es" else "5 days"),size=76,color="#ffb045",alpha=days)
    text(-66.5,21.8,("Ruta ilustrativa" if language == "es" else "Approximate route"),size=34,color="#97aaba")
    for i in range(5):
        rect(-73+2.7*i,25.7,2.4*phase(days*5,i,i+1),1.1,color="accent")
