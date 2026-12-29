# Turn a crank to drive a piston in cross section. Progress counts turns from the top. The rod must be longer than one crank radius.
# es: Pistón en corte con biela y manivela. Centro del cigüeñal, radio de manivela, avance en vueltas desde arriba y largo de biela en radios (mayor que 1).
# sample: progress 0.7
def piston(x,y,radius,progress=0,rod=3,color="#ffb75e"):
    r = radius
    a = progress*2*pi
    u,v = r*sin(a),r*cos(a)
    h = v+sqrt((rod*r)**2-u*u)
    with move(x,y):
        circle(0,0,r,color="#1d3046",stroke="#6998b0",width=4)
        rect(-r,h+0.45*r,2*r,(rod+1.9)*r-h-0.45*r,color=color,alpha=0.22)
        for side in [-1,1]:
            line(side*r,1.1*r,side*r,(rod+1.9)*r,color="#83a8bc",width=px(0.15*r))
        line(-1.08*r,(rod+1.9)*r,1.08*r,(rod+1.9)*r,color="#83a8bc",width=px(0.15*r))
        line(0,0,u,v,color=color,width=px(0.38*r))
        line(u,v,0,h,color="#bfd7e7",width=px(0.22*r))
        rect(-0.93*r,h-0.45*r,1.86*r,0.90*r,color="#5b7893",stroke="ink",width=3)
        for i in [0.23,0.34]:
            line(-0.92*r,h+i*r,0.92*r,h+i*r,color="#162233",width=4)
        for joint_x,joint_y in [(0,0),(u,v),(0,h)]:
            circle(joint_x,joint_y,0.15*r,color="#142238",stroke=color,width=4)

def draw(progress=0,rod=3,color="#ffb75e"):
    view(-4,4,-1.4,rod+2.3)
    piston(0,0,1,progress,rod,color)
