
gold = "#ffad55"
water = "#59dce6"
lilac = "#bb98ff"

def body(x,r,n,g,c):
    for z in [-0.42,0.42]:
        cylinder3(x,0,z,0.86*r,0.14,color=c)
    cylinder3(x,0,0,0.84*r,0.88,color=c)
    for i in range(n):
        a = radians(g+360*i/n)
        with move3(x+r*0.96*cos(a),r*0.96*sin(a),0), rotate3(g+360*i/n,(0,0,1)):
            box3(0,0,0,0.72,0.41,0.89,color=c)
    cylinder3(x,0,0.5,0.65*r,0.08,color="#263850")
    for i in range(6):
        a = radians(g+60*i)
        with move3(x+0.34*r*cos(a),0.34*r*sin(a),0.55), rotate3(g+60*i,(0,0,1)):
            box3(0,0,0,0.68*r,0.15*r,0.08,color=c)
    cylinder3(x,0,0.56,r*0.28,0.28,color=c)
    cylinder3(x,0,0,0.28,3.6,color="#a4b6d3")
    a = radians(g+90+7.5*(n/12-1))
    cylinder3(x+0.78*r*cos(a),0.78*r*sin(a),0.51,0.08*r,0.08,color="ink")

def draw(turns=0,lid=0,height=32):
    camera(22*(1-lid),height,21,target=(0,0,0),fov=30)
    box3(0,0,-1.72,14,9.6,0.4,color="#314967")
    for x in [-6.5,6.5]:
        for y in [-4.2,4.2]:
            cylinder3(x,y,-1.47,0.18,0.16,color="#b9cbe1")
    body(-4,2,12,turns*360,gold)
    body(2,4,24,-7.5-turns*180,water)
    if lid < 1:
        box3(0,0,2+lid*8,14,9.6,0.24,color="#6982a2",alpha=0.65*(1-lid))
