// Datos compartidos con mundo3.flg. Un registro por vertice, caja o trazo.
struct Dato {
    float3 p; uint color;
    float3 n; float alfa;
    float emite, pulido, ancho, punta;
};
struct Luz { float3 p; float potencia; float3 color; float relleno; };
cbuffer Camara : register(b0) {
    float3 ojo; float cerca;
    float3 derecha; float fx;
    float3 arriba; float fy;
    float3 frente; float lejos;
    float3 centro; float radio;
    float2 tam; uint cantidad, vidrio;
    uint sombras, foco; float perspectiva, niebla;
    uint ambiente; uint3 reserva;
    Luz luces[8];
};
StructuredBuffer<Dato> datos : register(t0);
Texture2D<float> mapa : register(t1);
Texture2DMS<float4,4> base : register(t2);
Texture2DMS<float,4> fondo : register(t3);
Texture2DMS<float4,4> suma : register(t4);
Texture2DMS<float2,4> densidad : register(t5);
Texture2D<float4> aura : register(t6);
Texture2DMS<float4,4> capa : register(t7);
SamplerState filtro : register(s0);
SamplerComparisonState compara : register(s1);

struct Salida {
    float4 pos : SV_Position;
    float3 p : POSITION;
    float3 n : NORMAL;
    float4 color : COLOR;
    nointerpolation float3 acabado : TEXCOORD;
};
static const float3 sol = float3(-0.48,-0.36,0.8);
float4 sombra(float3 p,uint j) {
    if (cantidad) {
        float3 q = p-luces[j].p;
        return float4(q.xy*0.42,-q.z-radio*0.003,-q.z);
    }
    float3 q = (p-centro)/radio;
    return float4(dot(q,float3(0.6,-0.8,0)),dot(q,float3(0.64,0.48,0.6)),0.5-dot(q,sol)*0.49,1);
}
float4 proyecta(float3 p) {
    float3 q = p-ojo;
    float z = dot(q,frente);
    return float4(dot(q,derecha)*fx,dot(q,arriba)*fy,lerp(z*0.25,z-cerca,perspectiva),lerp(lejos,z,perspectiva));
}
Salida punto(Dato a) {
    Salida o;
    o.p = a.p;
    o.n = a.n;
    o.pos = proyecta(a.p);
    o.color = float4(float3((a.color>>16)&255,(a.color>>8)&255,a.color&255)/255,a.alfa);
    o.acabado = float3(a.emite,a.pulido,a.ancho);
    return o;
}
StructuredBuffer<Dato> forma : register(t8);
Dato transformaCopia(uint i,uint j) {
    Dato a=datos[2*j], b=datos[2*j+1], f=forma[i];
    float3 x=a.n, y=b.p, z=b.n;
    float3 p=a.punta==0 ? f.p : f.n+(f.p-f.n)*a.punta;
    a.p+=x*p.x+y*p.y+z*p.z;
    a.n=normalize(cross(y,z)*f.n.x+cross(z,x)*f.n.y+cross(x,y)*f.n.z);
    return a;
}
Salida copia(uint i:SV_VertexID,uint j:SV_InstanceID) { return punto(transformaCopia(i,j)); }
float4 sombraCopia(uint i:SV_VertexID,uint j:SV_InstanceID):SV_Position {
    return sombra(transformaCopia(i,j).p,foco);
}

Salida malla(uint i:SV_VertexID) { return punto(datos[i]); }
float4 sombraMalla(uint i:SV_VertexID):SV_Position { return sombra(datos[i].p,foco); }

// Solo las tres caras que miran al observador.
Dato caja(uint i,bool luz) {
    Dato a = datos[i/18];
    uint eje = (i/6)%3;
    uint k = i%6;
    float u = (k==1 || k==2 || k==4) ? 1 : -1;
    float v = (k==2 || k>=4) ? 1 : -1;
    float3 dir = luz ? (cantidad ? luces[foco].p-a.p : sol) : lerp(-frente*lejos,ojo-a.p,perspectiva);
    float s = dir[eje]>=0 ? 1 : -1;
    float3 b = float3(s,u,v);
    float3 n = float3(s,0,0);
    a.p += abs(a.n)*(eje==0 ? b : eje==1 ? b.zxy : b.yzx);
    a.n = eje==0 ? n : eje==1 ? n.zxy : n.yzx;
    return a;
}
Salida cubos(uint i:SV_VertexID) { return punto(caja(i,false)); }
float4 sombraCaja(uint i:SV_VertexID):SV_Position { return sombra(caja(i,true).p,foco); }

Salida linea(uint i:SV_VertexID) {
    Dato a = datos[i/6];
    Salida o = punto(a);
    float4 p = o.pos, q = proyecta(a.n);
    if(p.w<cerca && q.w<cerca) { o.pos=float4(0,0,-1,1); return o; }
    if(p.w<cerca) p=lerp(p,q,(cerca-p.w)/(q.w-p.w));
    if(q.w<cerca) q=lerp(q,p,(cerca-q.w)/(p.w-q.w));
    float2 delta=(q.xy/q.w-p.xy/p.w)*tam*0.5;
    float largo=max(length(delta),0.0001);
    float2 d=delta/largo, n=float2(-d.y,d.x);
    float w=a.ancho*tam.y/1080;
    uint k=i%6;
    bool fin=k==1 || k==2 || k==4;
    float lado=(k==2 || k>=4) ? 1 : -1;
    float punta=min(w*4,largo*0.56);
    float2 offset=n*w*0.5*lado+d*w*(fin ? 0.42 : -0.42);
    if(a.punta==1 && fin) offset-=d*punta;
    if(a.punta==2) offset=fin ? 0 : n*lado*punta*0.46-d*punta;
    o.pos=fin || a.punta==2 ? q : p;
    o.pos.xy+=offset*2/tam*o.pos.w;
    o.pos.z-=lerp(lejos*0.0005,cerca*0.001,perspectiva);
    o.acabado.y=-1;
    return o;
}

float visibilidad(float3 p,float3 n,uint j) {
    float4 s=sombra(p+n*radio*0.0025,j);
    float3 uv=s.xyz/s.w;
    if(s.w<=0 || any(abs(uv.xy)>1)) return 1;
    uv.xy=uv.xy*float2(0.5,-0.5)+0.5;
    // Pendiente del plano receptor en coordenadas del mapa. Cada muestra
    // compara contra el plano en ese punto y no contra la profundidad central.
    float3 dx=ddx(uv), dy=ddy(uv);
    float det=dx.x*dy.y-dy.x*dx.y;
    float2 pendiente=abs(det)>1e-14 ? float2(dx.z*dy.y-dy.z*dx.y,dx.x*dy.z-dy.x*dx.z)/det : 0;
    float z=uv.z-(cantidad ? 0.000035 : 0.00075)-min(0.001,length(pendiente)/1536);
    float vis=0;
    [unroll] for(int k=0;k<20;k++) {
        float2 d=float2(cos(k*2.4),sin(k*2.4))*sqrt(k+0.5)*1.38/1536;
        vis+=mapa.SampleCmpLevelZero(compara,(clamp(uv.xy+d,0.0004,0.9996)+float2(j%2,j/2))*0.5,z+dot(d,pendiente));
    }
    return vis/20;
}
float3 alumbra(Salida a) {
    if(a.acabado.y<0) return a.color.rgb;
    float3 v=normalize(lerp(-frente*lejos,ojo-a.p,perspectiva));
    float3 n=normalize(a.n);
    if(dot(n,v)<0) n=-n;
    float vis=1;
    [branch] if(sombras) vis=visibilidad(a.p,n,0);
    float3 luz=float3(0.40,0.44,0.52)+0.1*n.z;
    luz+=saturate(dot(n,sol))*(cantidad ? 0.27 : 0.62*vis)+0.075;
    float especular=pow(saturate(dot(n,normalize(sol+v))),36)*0.58;
    for(uint j=0;j<cantidad;j++) {
        float3 l=luces[j].p-a.p;
        float paso=1;
        if(j==0) paso=vis;
        else if(sombras && j<4) paso=visibilidad(a.p,n,j);
        float pot=luces[j].potencia/(1+dot(l,l))*(0.08+0.92*paso);
        l=normalize(l);
        luz+=luces[j].color*pot*saturate(dot(l,n));
        especular+=pot*pow(saturate(dot(n,normalize(l+v))),48);
    }
    // Contraluz frio en el borde superior y relleno calido desde abajo.
    float borde=pow(1-saturate(dot(n,v)),2.5)*saturate(dot(n,0.72*derecha+0.7*arriba));
    luz+=float3(0.08,0.035,0.01)*saturate(-n.z);
    float tipo=round(a.acabado.z);
    float3 reflejo=reflect(-v,n);
    float fresnel=pow(1-saturate(dot(n,v)),3);
    float3 cielo=lerp(float3(.07,.10,.17),float3(.68,.83,1),smoothstep(-.3,.8,reflejo.z));
    float banda=exp(-abs(reflejo.z-.36)*15)+0.6*exp(-abs(reflejo.z+.31)*32);
    if(tipo==5) {
        float veta=sin(33*a.p.y+15*a.p.z+3*sin(1.8*a.p.x+2*a.p.y)+sin(a.p.z*37));
        a.color.rgb*=.90+.09*veta+.04*sin(4*veta);
    }
    float3 rgb=float3(0.27,0.38,0.55)*borde+a.color.rgb*(luz+0.5*a.acabado.x)+a.acabado.y*(especular+0.24*pow(1-saturate(dot(n,v)),3));
    if(tipo==1) rgb=a.color.rgb*(.38+1.1*cielo)+.46*banda+.5*especular;
    if(tipo==2 || tipo==6) rgb=lerp(rgb,cielo,.23+.65*fresnel)+banda*.25+especular*.55;
    if(tipo==4) rgb+=.13*banda+.13*fresnel;
    if(niebla>0) rgb=lerp(rgb,ambiente==1 ? float3(.74,.85,.96) : float3(.26,.33,.46),
                          1-exp(-niebla*max(0,dot(a.p-ojo,frente)/lejos-.53)));
    rgb=lerp(rgb,a.color.rgb,saturate(a.acabado.x));
    return min(rgb,0.82)+0.18*(1-exp(-max(rgb-0.82,0)/0.18));
}
// El alfa de base guarda emision. La cobertura sale de la profundidad.
float4 opaco(Salida a):SV_Target { return float4(alumbra(a),a.acabado.x); }
float4 primero(Salida a):SV_Target { return float4(alumbra(a),a.color.a); }
struct Mezcla { float4 color:SV_Target0; float2 espesor:SV_Target1; };
Mezcla transparente(Salida a) {
    Mezcla m;
    float z=rcp(max(0.001,a.pos.w)*lejos);
    float w=a.color.a*(vidrio==2 ? 1.0 : exp2(clamp(12*(1-z),-8,8)));
    float3 col;
    [branch] if(a.acabado.x>0 && a.acabado.z==7)
        col=a.color.rgb*(.88+.12*abs(dot(a.n,sol)));
    else col=alumbra(a);
    m.color=float4(col*w,w);
    m.espesor=float2(-log2(max(0.0001,1-a.color.a)),a.acabado.x*w);
    return m;
}

float4 pantalla(uint i:SV_VertexID):SV_Position {
    return float4(i==1 ? 3 : -1,i==2 ? 3 : -1,0,1);
}
float4 resplandor(float4 p:SV_Position):SV_Target {
    float3 c=0;
    [unroll] for(int y=0;y<4;y++) [unroll] for(int x=0;x<4;x++) {
        int2 q=int2(p.xy)*4+int2(x,y);
        float4 a=base.Load(q,0);
        float3 luz=a.rgb*a.a;
        if(vidrio) {
            float2 e=densidad.Load(q,0);
            float4 s=suma.Load(q,0);
            luz=lerp(luz,s.rgb*min(.10,e.y/max(.00001,s.a))/max(.00001,s.a),1-exp2(-e.x));
        }
        c+=luz;
    }
    return float4(c/16,1);
}
float oclusion(int2 p,float z) {
    float t=0;
    // Pares opuestos para que un plano inclinado no se oscurezca.
    [unroll] for(int k=0;k<6;k++) {
        float2 d=float2(cos(k*2.4),sin(k*2.4))*(k+1)*tam.y/370;
        float2 v=float2(fondo.Load(p+int2(d),0),fondo.Load(p-int2(d),0));
        float2 delta=(z-v)/max(1-z,0.000001);
        t+=saturate((delta.x+delta.y)*27-0.03)*saturate(1-max(abs(delta.x),abs(delta.y))*7);
    }
    return 1-t*0.049;
}
float4 termina(float4 pos:SV_Position):SV_Target {
    int2 p=int2(pos.xy);
    float4 c=0;
    float z=fondo.Load(p,0);
    float ao=z<1 ? oclusion(p,z) : 1;
    [unroll] for(int i=0;i<4;i++) {
        float4 a=base.Load(p,i);
        float4 b=float4(a.rgb*ao,fondo.Load(p,i)<1 ? 1 : 0);
        if(vidrio) {
            float4 s=suma.Load(p,i);
            float2 esp=densidad.Load(p,i);
            float alfa=1-exp2(-esp.x);
            float emision=saturate(esp.y/max(0.00001,s.a));
            float4 delante=0;
            if(vidrio==2) {
                delante=capa.Load(p,i);
                s-=float4(delante.rgb,1)*delante.a;
                alfa=saturate((alfa-delante.a)/max(1-delante.a,0.00001));
                if(s.a<0.0001) alfa=0;
            }
            float3 tono=saturate(s.rgb/max(0.000001,s.a));
            float3 sumaLuz=1-(1-b.rgb)*exp(-tono*alfa*(1.25+emision*2.1));
            b=lerp(b,float4(tono,1),alfa);
            b.rgb=lerp(b.rgb,sumaLuz,saturate(emision*4));
            b=lerp(b,float4(delante.rgb,1),delante.a);
        }
        c+=b*0.25;
    }
    float2 uv=pos.xy/tam;
    float nivel=log2(tam.y/1080);
    float3 halo=aura.SampleLevel(filtro,uv,2.5+nivel).rgb*0.23+
                aura.SampleLevel(filtro,uv,4+nivel).rgb*0.42+
                aura.SampleLevel(filtro,uv,5.5+nivel).rgb*0.62;
    c.rgb+=halo*(1-saturate(c.rgb));
    c.a=max(c.a,max(c.r,max(c.g,c.b)));
    if(ambiente!=0) {
        float3 fondoRGB=ambiente==1 ? lerp(float3(.23,.54,.87),float3(.93,.95,.97),smoothstep(0,.86,uv.y)) :
            float3(.055,.065,.1)+float3(.15,.18,.24)*exp(-4*dot(uv-.5,uv-.5));
        c.rgb+=fondoRGB*(1-c.a);
        c.a=1;
    }
    return c;
}
