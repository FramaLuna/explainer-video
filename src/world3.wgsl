// Match Uniforms3 and the 48-byte Record3 layout.
struct Light { p:vec3f, power:f32, color:vec3f, padding_light:f32 }
struct Camera {
    eye:vec3f, near_clip:f32, right_axis:vec3f, fx:f32, up_axis:vec3f, fy:f32,
    forward:vec3f, far_clip:f32, center:vec3f, radius:f32,
    size_hint:vec2f, light_count:u32, glass:u32,
    shadows:u32, focus:u32, perspective:f32, fog:f32,
    ambient:u32, r1:u32, r2:u32, r3:u32, lights:array<Light,8>
}
struct Record {
    p:vec3f, color:u32, n:vec3f, opacity:f32,
    emission_factor:f32, polish:f32, width_px:f32, tip:f32
}
@group(0) @binding(0) var<uniform> c:Camera;
@group(0) @binding(1) var<storage,read> records3:array<Record>;
@group(0) @binding(2) var<storage,read> shape:array<Record>;
@group(0) @binding(3) var shadow_map:texture_depth_2d;
@group(0) @binding(4) var shadow_sampler:sampler_comparison;
@group(0) @binding(5) var base:texture_multisampled_2d<f32>;
@group(0) @binding(6) var depth_samples:texture_depth_multisampled_2d;
@group(0) @binding(7) var accum_color:texture_multisampled_2d<f32>;
@group(0) @binding(8) var density:texture_multisampled_2d<f32>;
@group(0) @binding(9) var layer:texture_multisampled_2d<f32>;
@group(0) @binding(10) var aura:texture_2d<f32>;
@group(0) @binding(11) var image_sampler:sampler;
const sun=vec3f(-0.48,-0.36,0.8);
struct Output {
    @builtin(position) pos:vec4f,
    @location(0) p:vec3f, @location(1) n:vec3f, @location(2) color:vec4f,
    @location(3) @interpolate(flat) finish_data:vec3f
}
fn shadow(p:vec3f,j:u32)->vec4f {
    if c.light_count!=0 {
        let q=p-c.lights[j].p;
        return vec4f(q.xy*.42,-q.z-c.radius*.003,-q.z);
    }
    let q=(p-c.center)/c.radius;
    return vec4f(dot(q,vec3f(.6,-.8,0)),dot(q,vec3f(.64,.48,.6)),.5-dot(q,sun)*.49,1);
}
fn project(p:vec3f)->vec4f {
    let q=p-c.eye;
    let z=dot(q,c.forward);
    return vec4f(dot(q,c.right_axis)*c.fx,dot(q,c.up_axis)*c.fy,mix(z*.25,z-c.near_clip,c.perspective),mix(c.far_clip,z,c.perspective));
}
// The first instance index selects a mesh, box, line or instance.
fn piece(i:u32,j:u32,light:bool)->Record {
    if j==0 {return records3[i];}
    if j==2 {return records3[i/6];}
    if j>=3 {
        let k=2*(j-3);
        var a=records3[k];
        let b=records3[k+1];
        let f=shape[i];
        let x=a.n; let y=b.p; let z=b.n;
        let p=select(f.p,f.n+(f.p-f.n)*a.tip,a.tip!=0);
        a.p+=x*p.x+y*p.y+z*p.z;
        a.n=normalize(cross(y,z)*f.n.x+cross(z,x)*f.n.y+cross(x,y)*f.n.z);
        return a;
    }
    var a=records3[i/18];
    let axis_name=(i/6)%3;
    let k=i%6;
    let u=select(-1.,1.,k==1 || k==2 || k==4);
    let v=select(-1.,1.,k==2 || k>=4);
    let dir=select(mix(-c.forward*c.far_clip,c.eye-a.p,c.perspective),select(sun,c.lights[c.focus].p-a.p,c.light_count!=0),light);
    let s=select(-1.,1.,dir[axis_name]>=0);
    let b=vec3f(s,u,v);
    let n=vec3f(s,0,0);
    a.p+=abs(a.n)*select(select(b.yzx,b.zxy,axis_name==1),b,axis_name==0);
    a.n=select(select(n.yzx,n.zxy,axis_name==1),n,axis_name==0);
    return a;
}
@vertex fn depth_pass(@builtin(vertex_index) i:u32,@builtin(instance_index) j:u32)->@builtin(position) vec4f {
    return shadow(piece(i,j,true).p,c.focus);
}
@vertex fn vertex_main(@builtin(vertex_index) i:u32,@builtin(instance_index) j:u32)->Output {
    let a=piece(i,j,false);
    var o:Output;
    o.p=a.p; o.n=a.n; o.pos=project(a.p);
    o.color=vec4f(vec3f(vec3u(a.color>>16u,a.color>>8u,a.color)&vec3u(255))/255.,a.opacity);
    o.finish_data=vec3f(a.emission_factor,a.polish,a.width_px);
    if j!=2 {return o;}
    var p=o.pos;
    var q=project(a.n);
    if p.w<c.near_clip && q.w<c.near_clip {o.pos=vec4f(0,0,-1,1);return o;}
    if p.w<c.near_clip {p=mix(p,q,(c.near_clip-p.w)/(q.w-p.w));}
    if q.w<c.near_clip {q=mix(q,p,(c.near_clip-q.w)/(p.w-q.w));}
    let delta=(q.xy/q.w-p.xy/p.w)*c.size_hint*.5;
    let extent=max(length(delta),.0001);
    let d=delta/extent; let n=vec2f(-d.y,d.x);
    let w=a.width_px*c.size_hint.y/1080.;
    let k=i%6;
    let final_state=k==1 || k==2 || k==4;
    let side_len=select(-1.,1.,k==2 || k>=4);
    let tip=min(w*4,extent*.56);
    var shift=n*w*.5*side_len+d*w*select(-.42,.42,final_state);
    if a.tip==1 && final_state {shift-=d*tip;}
    if a.tip==2 {shift=select(n*side_len*tip*.46-d*tip,vec2f(0),final_state);}
    o.pos=select(p,q,final_state || a.tip==2);
    o.pos+=vec4f(shift*2/c.size_hint*o.pos.w,-mix(c.far_clip*.0005,c.near_clip*.001,c.perspective),0);
    o.finish_data.y=-1;
    return o;
}
fn visibility(p:vec3f,n:vec3f,j:u32)->f32 {
    let s=shadow(p+n*c.radius*.0025,j);
    let uv=vec3f(s.xy/s.w*vec2f(.5,-.5)+.5,s.z/s.w);
    let dx=dpdx(uv); let dy=dpdy(uv);
    if s.w<=0 || any(abs(s.xy)>vec2f(s.w)) {return 1;}
    let det=dx.x*dy.y-dy.x*dx.y;
    let slope_at=select(vec2f(0),vec2f(dx.z*dy.y-dy.z*dx.y,dx.x*dy.z-dy.x*dx.z)/det,abs(det)>1e-14);
    let z=uv.z-select(.00075,.000035,c.light_count!=0)-min(.001,length(slope_at)/1536.);
    var vis=0.;
    for(var k=0.;k<20;k+=1.){
        let d=vec2f(cos(k*2.4),sin(k*2.4))*sqrt(k+.5)*1.38/1536.;
        vis+=textureSampleCompareLevel(shadow_map,shadow_sampler,(clamp(uv.xy+d,vec2f(.0004),vec2f(.9996))+vec2f(vec2u(j%2,j/2)))*.5,z+dot(d,slope_at));
    }
    return vis/20.;
}
fn illuminate(a:Output)->vec3f {
    let v=normalize(mix(-c.forward*c.far_clip,c.eye-a.p,c.perspective));
    var n=normalize(a.n);
    if dot(n,v)<0 {n=-n;}
    var vis=1.;
    if c.shadows!=0 {vis=visibility(a.p,n,0);}
    var light=vec3f(.4,.44,.52)+.1*n.z;
    light+=vec3f(saturate(dot(n,sun))*select(.62*vis,.27,c.light_count!=0)+.075);
    var specular=pow(saturate(dot(n,normalize(sun+v))),36)*.58;
    for(var j=0u;j<c.light_count;j++){
        let l=c.lights[j].p-a.p;
        var increment=1.;
        if j==0 {increment=vis;}
        else if c.shadows!=0 && j<4 {increment=visibility(a.p,n,j);}
        let pot=c.lights[j].power/(1+dot(l,l))*(.08+.92*increment);
        light+=c.lights[j].color*pot*saturate(dot(normalize(l),n));
        specular+=pot*pow(saturate(dot(n,normalize(normalize(l)+v))),48);
    }
    if a.finish_data.y<0 {return a.color.rgb;}
    let border=pow(1-saturate(dot(n,v)),2.5)*saturate(dot(n,.72*c.right_axis+.7*c.up_axis));
    light+=vec3f(.08,.035,.01)*saturate(-n.z);
    let value_type=round(a.finish_data.z);
    let reflection=reflect(-v,n);
    let fresnel=pow(1-saturate(dot(n,v)),3);
    let sky=mix(vec3f(.07,.1,.17),vec3f(.68,.83,1),smoothstep(-.3,.8,reflection.z));
    let band=exp(-abs(reflection.z-.36)*15)+.6*exp(-abs(reflection.z+.31)*32);
    var color=a.color.rgb;
    if value_type==5 {
        let grain=sin(33*a.p.y+15*a.p.z+3*sin(1.8*a.p.x+2*a.p.y)+sin(a.p.z*37));
        color*=.90+.09*grain+.04*sin(4*grain);
    }
    var rgb=vec3f(.27,.38,.55)*border+color*(light+.5*a.finish_data.x)+a.finish_data.y*(specular+.24*fresnel);
    if value_type==1 {rgb=color*(.38+1.1*sky)+.46*band+.5*specular;}
    if value_type==2 || value_type==6 {rgb=mix(rgb,sky,.23+.65*fresnel)+band*.25+specular*.55;}
    if value_type==4 {rgb+=vec3f(.13*band+.13*fresnel);}
    if c.fog>0 {rgb=mix(rgb,select(vec3f(.26,.33,.46),vec3f(.74,.85,.96),c.ambient==1),1-exp(-c.fog*max(0.,dot(a.p-c.eye,c.forward)/c.far_clip-.53)));}
    rgb=mix(rgb,color,saturate(a.finish_data.x));
    return min(rgb,vec3f(.82))+.18*(1-exp(-max(rgb-.82,vec3f(0))/.18));
}
@fragment fn opaque(a:Output)->@location(0) vec4f {return vec4f(illuminate(a),a.finish_data.x);}
@fragment fn first_layer(a:Output)->@location(0) vec4f {return vec4f(illuminate(a),a.color.a);}
struct Blend { @location(0) color:vec4f,@location(1) thickness:vec2f }
@fragment fn transparent(a:Output)->Blend {
    // Alpha accumulation matches dense volumes on D3D11.
    // Sparse scenes also retain the exact front layer.
    let w=a.color.a;
    var col=illuminate(a);
    if a.finish_data.x>0 && a.finish_data.z==7 {col=a.color.rgb*(.88+.12*abs(dot(a.n,sun)));}
    return Blend(vec4f(col*w,w),vec2f(-log2(max(.0001,1-a.color.a)),a.finish_data.x*w));
}
@vertex fn screen_quad(@builtin(vertex_index) i:u32)->@builtin(position) vec4f {
    return vec4f(select(-1.,3.,i==1),select(-1.,3.,i==2),0,1);
}
@fragment fn bloom(@builtin(position) p:vec4f)->@location(0) vec4f {
    var color=vec3f(0);
    for(var y=0;y<4;y++){
        for(var x=0;x<4;x++){
            let q=vec2i(p.xy)*4+vec2i(x,y);
            let a=textureLoad(base,q,0);
            var light=a.rgb*a.a;
            if c.glass!=0 {
                let e=textureLoad(density,q,0);
                let s=textureLoad(accum_color,q,0);
                light=mix(light,s.rgb*min(.10,e.y/max(.00001,s.a))/max(.00001,s.a),1-exp2(-e.x));
            }
            color+=light;
        }
    }
    return vec4f(color/16,1);
}
@fragment fn reduce(@builtin(position) p:vec4f)->@location(0) vec4f {
    let size_hint=max(textureDimensions(aura)/2u,vec2u(1));
    return textureSampleLevel(aura,image_sampler,p.xy/vec2f(size_hint),0);
}
fn occlusion(p:vec2i,z:f32)->f32 {
    var t=0.;
    for(var k=0.;k<6;k+=1.){
        let d=vec2i(vec2f(cos(k*2.4),sin(k*2.4))*(k+1)*c.size_hint.y/370.);
        let v=vec2f(textureLoad(depth_samples,p+d,0),textureLoad(depth_samples,p-d,0));
        let delta=(z-v)/max(1-z,.000001);
        t+=saturate((delta.x+delta.y)*27-.03)*saturate(1-max(abs(delta.x),abs(delta.y))*7);
    }
    return 1-t*.049;
}
@fragment fn finish(@builtin(position) pos:vec4f)->@location(0) vec4f {
    let p=vec2i(pos.xy);
    var color=vec4f(0);
    let z=textureLoad(depth_samples,p,0);
    let ao=select(1.,occlusion(p,z),z<1);
    let audio_samples=textureNumSamples(base);
    for(var i=0u;i<audio_samples;i++){
        let a=textureLoad(base,p,i);
        var b=vec4f(a.rgb*ao,select(0.,1.,textureLoad(depth_samples,p,i)<1));
        if c.glass!=0 {
            var s=textureLoad(accum_color,p,i);
            let padding=textureLoad(density,p,i);
            var opacity=1-exp2(-padding.x);
            let emission=saturate(padding.y/max(.00001,s.a));
            var in_front=vec4f(0);
            if c.glass==2 {
                in_front=textureLoad(layer,p,i);
                s-=vec4f(in_front.rgb,1)*in_front.a;
                opacity=saturate((opacity-in_front.a)/max(1-in_front.a,.00001));
                if s.a<.0001 {opacity=0;}
            }
            let hue=saturate(s.rgb/max(.000001,s.a));
            let addLight=1-(1-b.rgb)*exp(-hue*opacity*(1.25+emission*2.1));
            b=mix(b,vec4f(hue,1),opacity);
            b=vec4f(mix(b.rgb,addLight,saturate(emission*4)),b.a);
            b=mix(b,vec4f(in_front.rgb,1),in_front.a);
        }
        color+=b/f32(audio_samples);
    }
    let uv=pos.xy/c.size_hint;
    let level=log2(c.size_hint.y/1080.);
    let halo=textureSampleLevel(aura,image_sampler,uv,2.5+level).rgb*.23+
             textureSampleLevel(aura,image_sampler,uv,4+level).rgb*.42+
             textureSampleLevel(aura,image_sampler,uv,5.5+level).rgb*.62;
    let rgb=color.rgb+halo*(1-saturate(color.rgb));
    color=vec4f(rgb,max(color.a,max(rgb.r,max(rgb.g,rgb.b))));
    if c.ambient!=0 {
        let backgroundRGB=select(vec3f(.055,.065,.1)+vec3f(.15,.18,.24)*exp(-4*dot(uv-.5,uv-.5)),
            mix(vec3f(.23,.54,.87),vec3f(.93,.95,.97),smoothstep(0,.86,uv.y)),c.ambient==1);
        color=vec4f(color.rgb+backgroundRGB*(1-color.a),1);
    }
    return color;
}
