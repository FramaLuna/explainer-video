// Mantener la disposición de Uniformes3 y Dato3 (48 bytes).
struct Luz { p:vec3f, potencia:f32, color:vec3f, relleno:f32 }
struct Camara {
    ojo:vec3f, cerca:f32, derecha:vec3f, fx:f32, arriba:vec3f, fy:f32,
    frente:vec3f, lejos:f32, centro:vec3f, radio:f32,
    tam:vec2f, cantidad:u32, vidrio:u32,
    sombras:u32, foco:u32, perspectiva:f32, niebla:f32,
    ambiente:u32, r1:u32, r2:u32, r3:u32, luces:array<Luz,8>
}
struct Dato {
    p:vec3f, color:u32, n:vec3f, alfa:f32,
    emite:f32, pulido:f32, ancho:f32, punta:f32
}
@group(0) @binding(0) var<uniform> c:Camara;
@group(0) @binding(1) var<storage,read> datos:array<Dato>;
@group(0) @binding(2) var<storage,read> forma:array<Dato>;
@group(0) @binding(3) var mapa:texture_depth_2d;
@group(0) @binding(4) var compara:sampler_comparison;
@group(0) @binding(5) var base:texture_multisampled_2d<f32>;
@group(0) @binding(6) var fondo:texture_depth_multisampled_2d;
@group(0) @binding(7) var suma:texture_multisampled_2d<f32>;
@group(0) @binding(8) var densidad:texture_multisampled_2d<f32>;
@group(0) @binding(9) var capa:texture_multisampled_2d<f32>;
@group(0) @binding(10) var aura:texture_2d<f32>;
@group(0) @binding(11) var filtro:sampler;
const sol=vec3f(-0.48,-0.36,0.8);
struct Salida {
    @builtin(position) pos:vec4f,
    @location(0) p:vec3f, @location(1) n:vec3f, @location(2) color:vec4f,
    @location(3) @interpolate(flat) acabado:vec3f
}
fn sombra(p:vec3f,j:u32)->vec4f {
    if c.cantidad!=0 {
        let q=p-c.luces[j].p;
        return vec4f(q.xy*.42,-q.z-c.radio*.003,-q.z);
    }
    let q=(p-c.centro)/c.radio;
    return vec4f(dot(q,vec3f(.6,-.8,0)),dot(q,vec3f(.64,.48,.6)),.5-dot(q,sol)*.49,1);
}
fn proyecta(p:vec3f)->vec4f {
    let q=p-c.ojo;
    let z=dot(q,c.frente);
    return vec4f(dot(q,c.derecha)*c.fx,dot(q,c.arriba)*c.fy,mix(z*.25,z-c.cerca,c.perspectiva),mix(c.lejos,z,c.perspectiva));
}
// El primer índice de instancia selecciona malla, caja, línea o copia.
fn pieza(i:u32,j:u32,luz:bool)->Dato {
    if j==0 {return datos[i];}
    if j==2 {return datos[i/6];}
    if j>=3 {
        let k=2*(j-3);
        var a=datos[k];
        let b=datos[k+1];
        let f=forma[i];
        let x=a.n; let y=b.p; let z=b.n;
        let p=select(f.p,f.n+(f.p-f.n)*a.punta,a.punta!=0);
        a.p+=x*p.x+y*p.y+z*p.z;
        a.n=normalize(cross(y,z)*f.n.x+cross(z,x)*f.n.y+cross(x,y)*f.n.z);
        return a;
    }
    var a=datos[i/18];
    let eje=(i/6)%3;
    let k=i%6;
    let u=select(-1.,1.,k==1 || k==2 || k==4);
    let v=select(-1.,1.,k==2 || k>=4);
    let dir=select(mix(-c.frente*c.lejos,c.ojo-a.p,c.perspectiva),select(sol,c.luces[c.foco].p-a.p,c.cantidad!=0),luz);
    let s=select(-1.,1.,dir[eje]>=0);
    let b=vec3f(s,u,v);
    let n=vec3f(s,0,0);
    a.p+=abs(a.n)*select(select(b.yzx,b.zxy,eje==1),b,eje==0);
    a.n=select(select(n.yzx,n.zxy,eje==1),n,eje==0);
    return a;
}
@vertex fn profundidad(@builtin(vertex_index) i:u32,@builtin(instance_index) j:u32)->@builtin(position) vec4f {
    return sombra(pieza(i,j,true).p,c.foco);
}
@vertex fn vertice(@builtin(vertex_index) i:u32,@builtin(instance_index) j:u32)->Salida {
    let a=pieza(i,j,false);
    var o:Salida;
    o.p=a.p; o.n=a.n; o.pos=proyecta(a.p);
    o.color=vec4f(vec3f(vec3u(a.color>>16u,a.color>>8u,a.color)&vec3u(255))/255.,a.alfa);
    o.acabado=vec3f(a.emite,a.pulido,a.ancho);
    if j!=2 {return o;}
    var p=o.pos;
    var q=proyecta(a.n);
    if p.w<c.cerca && q.w<c.cerca {o.pos=vec4f(0,0,-1,1);return o;}
    if p.w<c.cerca {p=mix(p,q,(c.cerca-p.w)/(q.w-p.w));}
    if q.w<c.cerca {q=mix(q,p,(c.cerca-q.w)/(p.w-q.w));}
    let delta=(q.xy/q.w-p.xy/p.w)*c.tam*.5;
    let largo=max(length(delta),.0001);
    let d=delta/largo; let n=vec2f(-d.y,d.x);
    let w=a.ancho*c.tam.y/1080.;
    let k=i%6;
    let fin=k==1 || k==2 || k==4;
    let lado=select(-1.,1.,k==2 || k>=4);
    let punta=min(w*4,largo*.56);
    var despl=n*w*.5*lado+d*w*select(-.42,.42,fin);
    if a.punta==1 && fin {despl-=d*punta;}
    if a.punta==2 {despl=select(n*lado*punta*.46-d*punta,vec2f(0),fin);}
    o.pos=select(p,q,fin || a.punta==2);
    o.pos+=vec4f(despl*2/c.tam*o.pos.w,-mix(c.lejos*.0005,c.cerca*.001,c.perspectiva),0);
    o.acabado.y=-1;
    return o;
}
fn visibilidad(p:vec3f,n:vec3f,j:u32)->f32 {
    let s=sombra(p+n*c.radio*.0025,j);
    let uv=vec3f(s.xy/s.w*vec2f(.5,-.5)+.5,s.z/s.w);
    let dx=dpdx(uv); let dy=dpdy(uv);
    if s.w<=0 || any(abs(s.xy)>vec2f(s.w)) {return 1;}
    let det=dx.x*dy.y-dy.x*dx.y;
    let pendiente=select(vec2f(0),vec2f(dx.z*dy.y-dy.z*dx.y,dx.x*dy.z-dy.x*dx.z)/det,abs(det)>1e-14);
    let z=uv.z-select(.00075,.000035,c.cantidad!=0)-min(.001,length(pendiente)/1536.);
    var vis=0.;
    for(var k=0.;k<20;k+=1.){
        let d=vec2f(cos(k*2.4),sin(k*2.4))*sqrt(k+.5)*1.38/1536.;
        vis+=textureSampleCompareLevel(mapa,compara,(clamp(uv.xy+d,vec2f(.0004),vec2f(.9996))+vec2f(vec2u(j%2,j/2)))*.5,z+dot(d,pendiente));
    }
    return vis/20.;
}
fn alumbra(a:Salida)->vec3f {
    let v=normalize(mix(-c.frente*c.lejos,c.ojo-a.p,c.perspectiva));
    var n=normalize(a.n);
    if dot(n,v)<0 {n=-n;}
    var vis=1.;
    if c.sombras!=0 {vis=visibilidad(a.p,n,0);}
    var luz=vec3f(.4,.44,.52)+.1*n.z;
    luz+=vec3f(saturate(dot(n,sol))*select(.62*vis,.27,c.cantidad!=0)+.075);
    var especular=pow(saturate(dot(n,normalize(sol+v))),36)*.58;
    for(var j=0u;j<c.cantidad;j++){
        let l=c.luces[j].p-a.p;
        var paso=1.;
        if j==0 {paso=vis;}
        else if c.sombras!=0 && j<4 {paso=visibilidad(a.p,n,j);}
        let pot=c.luces[j].potencia/(1+dot(l,l))*(.08+.92*paso);
        luz+=c.luces[j].color*pot*saturate(dot(normalize(l),n));
        especular+=pot*pow(saturate(dot(n,normalize(normalize(l)+v))),48);
    }
    if a.acabado.y<0 {return a.color.rgb;}
    let borde=pow(1-saturate(dot(n,v)),2.5)*saturate(dot(n,.72*c.derecha+.7*c.arriba));
    luz+=vec3f(.08,.035,.01)*saturate(-n.z);
    let tipo=round(a.acabado.z);
    let reflejo=reflect(-v,n);
    let fresnel=pow(1-saturate(dot(n,v)),3);
    let cielo=mix(vec3f(.07,.1,.17),vec3f(.68,.83,1),smoothstep(-.3,.8,reflejo.z));
    let banda=exp(-abs(reflejo.z-.36)*15)+.6*exp(-abs(reflejo.z+.31)*32);
    var color=a.color.rgb;
    if tipo==5 {
        let veta=sin(33*a.p.y+15*a.p.z+3*sin(1.8*a.p.x+2*a.p.y)+sin(a.p.z*37));
        color*=.90+.09*veta+.04*sin(4*veta);
    }
    var rgb=vec3f(.27,.38,.55)*borde+color*(luz+.5*a.acabado.x)+a.acabado.y*(especular+.24*fresnel);
    if tipo==1 {rgb=color*(.38+1.1*cielo)+.46*banda+.5*especular;}
    if tipo==2 || tipo==6 {rgb=mix(rgb,cielo,.23+.65*fresnel)+banda*.25+especular*.55;}
    if tipo==4 {rgb+=vec3f(.13*banda+.13*fresnel);}
    if c.niebla>0 {rgb=mix(rgb,select(vec3f(.26,.33,.46),vec3f(.74,.85,.96),c.ambiente==1),1-exp(-c.niebla*max(0.,dot(a.p-c.ojo,c.frente)/c.lejos-.53)));}
    rgb=mix(rgb,color,saturate(a.acabado.x));
    return min(rgb,vec3f(.82))+.18*(1-exp(-max(rgb-.82,vec3f(0))/.18));
}
@fragment fn opaco(a:Salida)->@location(0) vec4f {return vec4f(alumbra(a),a.acabado.x);}
@fragment fn primero(a:Salida)->@location(0) vec4f {return vec4f(alumbra(a),a.color.a);}
struct Mezcla { @location(0) color:vec4f,@location(1) espesor:vec2f }
@fragment fn transparente(a:Salida)->Mezcla {
    // La acumulación por alfa iguala los volúmenes densos de D3D11.
    // En escenas livianas se separa además la capa delantera exacta.
    let w=a.color.a;
    var col=alumbra(a);
    if a.acabado.x>0 && a.acabado.z==7 {col=a.color.rgb*(.88+.12*abs(dot(a.n,sol)));}
    return Mezcla(vec4f(col*w,w),vec2f(-log2(max(.0001,1-a.color.a)),a.acabado.x*w));
}
@vertex fn pantalla(@builtin(vertex_index) i:u32)->@builtin(position) vec4f {
    return vec4f(select(-1.,3.,i==1),select(-1.,3.,i==2),0,1);
}
@fragment fn resplandor(@builtin(position) p:vec4f)->@location(0) vec4f {
    var color=vec3f(0);
    for(var y=0;y<4;y++){
        for(var x=0;x<4;x++){
            let q=vec2i(p.xy)*4+vec2i(x,y);
            let a=textureLoad(base,q,0);
            var luz=a.rgb*a.a;
            if c.vidrio!=0 {
                let e=textureLoad(densidad,q,0);
                let s=textureLoad(suma,q,0);
                luz=mix(luz,s.rgb*min(.10,e.y/max(.00001,s.a))/max(.00001,s.a),1-exp2(-e.x));
            }
            color+=luz;
        }
    }
    return vec4f(color/16,1);
}
@fragment fn reduce(@builtin(position) p:vec4f)->@location(0) vec4f {
    let tam=max(textureDimensions(aura)/2u,vec2u(1));
    return textureSampleLevel(aura,filtro,p.xy/vec2f(tam),0);
}
fn oclusion(p:vec2i,z:f32)->f32 {
    var t=0.;
    for(var k=0.;k<6;k+=1.){
        let d=vec2i(vec2f(cos(k*2.4),sin(k*2.4))*(k+1)*c.tam.y/370.);
        let v=vec2f(textureLoad(fondo,p+d,0),textureLoad(fondo,p-d,0));
        let delta=(z-v)/max(1-z,.000001);
        t+=saturate((delta.x+delta.y)*27-.03)*saturate(1-max(abs(delta.x),abs(delta.y))*7);
    }
    return 1-t*.049;
}
@fragment fn termina(@builtin(position) pos:vec4f)->@location(0) vec4f {
    let p=vec2i(pos.xy);
    var color=vec4f(0);
    let z=textureLoad(fondo,p,0);
    let ao=select(1.,oclusion(p,z),z<1);
    let muestras=textureNumSamples(base);
    for(var i=0u;i<muestras;i++){
        let a=textureLoad(base,p,i);
        var b=vec4f(a.rgb*ao,select(0.,1.,textureLoad(fondo,p,i)<1));
        if c.vidrio!=0 {
            var s=textureLoad(suma,p,i);
            let esp=textureLoad(densidad,p,i);
            var alfa=1-exp2(-esp.x);
            let emision=saturate(esp.y/max(.00001,s.a));
            var delante=vec4f(0);
            if c.vidrio==2 {
                delante=textureLoad(capa,p,i);
                s-=vec4f(delante.rgb,1)*delante.a;
                alfa=saturate((alfa-delante.a)/max(1-delante.a,.00001));
                if s.a<.0001 {alfa=0;}
            }
            let tono=saturate(s.rgb/max(.000001,s.a));
            let sumaLuz=1-(1-b.rgb)*exp(-tono*alfa*(1.25+emision*2.1));
            b=mix(b,vec4f(tono,1),alfa);
            b=vec4f(mix(b.rgb,sumaLuz,saturate(emision*4)),b.a);
            b=mix(b,vec4f(delante.rgb,1),delante.a);
        }
        color+=b/f32(muestras);
    }
    let uv=pos.xy/c.tam;
    let nivel=log2(c.tam.y/1080.);
    let halo=textureSampleLevel(aura,filtro,uv,2.5+nivel).rgb*.23+
             textureSampleLevel(aura,filtro,uv,4+nivel).rgb*.42+
             textureSampleLevel(aura,filtro,uv,5.5+nivel).rgb*.62;
    let rgb=color.rgb+halo*(1-saturate(color.rgb));
    color=vec4f(rgb,max(color.a,max(rgb.r,max(rgb.g,rgb.b))));
    if c.ambiente!=0 {
        let fondoRGB=select(vec3f(.055,.065,.1)+vec3f(.15,.18,.24)*exp(-4*dot(uv-.5,uv-.5)),
            mix(vec3f(.23,.54,.87),vec3f(.93,.95,.97),smoothstep(0,.86,uv.y)),c.ambiente==1);
        color=vec4f(color.rgb+fondoRGB*(1-color.a),1);
    }
    return color;
}
