# Orbit a ball-and-stick model. Supply atomic numbers, xyz triples and pairs of zero-based atom indices for bonds.
# es: Modelo de bolas y varillas. atomos por número atómico, posiciones en ternas xyz, enlaces por pares desde 0, avance gira la cámara.
# sample: progress 0.7
def molecule(x=0,y=0,z=0,size=1,atoms=[1,8,1],positions=[-1.42,0,-0.55,0,0,0.55,1.42,0,-0.55],bonds=[0,1,1,2]):
    colors={1:"#e7f2ff",8:"#f25758",6:"#59647a",7:"#4c92ff",16:"#ffce49",17:"#68d788"}
    with move3(x,y,z), scale3(size):
        for j in range(0,len(bonds),2):
            a,b=int(bonds[j])*3,int(bonds[j+1])*3
            tube3([(positions[k],positions[k+1],positions[k+2]) for k in [a,b]],0.14,color="#a2bdd4")
        for i,s in enumerate(atoms):
            with group("atom"+str(i)):
                sphere3(positions[i*3],positions[i*3+1],positions[i*3+2],0.48 if s==1 else 0.72,color=colors[s] if s in colors else "#b796f4")
def draw(progress=0.7,atoms=[1,8,1],positions=[-1.42,0,-0.55,0,0,0.55,1.42,0,-0.55],bonds=[0,1,1,2],distance=5):
    camera(100*progress-50,16,distance,fov=36)
    molecule(0,0,0,1,atoms,positions,bonds)