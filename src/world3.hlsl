// Shared with world3.flg. One record per vertex, box or stroke.
struct Record {
    float3 p; uint color;
    float3 n; float opacity;
    float emission_factor, polish, width_px, tip;
};
struct Light { float3 p; float power; float3 color; float padding_light; };
cbuffer Camera : register(b0) {
    float3 eye; float near_clip;
    float3 right_axis; float fx;
    float3 up_axis; float fy;
    float3 forward; float far_clip;
    float3 center; float radius;
    float2 size_hint; uint light_count, glass;
    uint shadows, focus; float perspective, fog;
    uint ambient; uint3 padding_;
    Light lights[8];
};
StructuredBuffer<Record> records3 : register(t0);
Texture2D<float> shadow_map : register(t1);
Texture2DMS<float4,4> base : register(t2);
Texture2DMS<float,4> depth_samples : register(t3);
Texture2DMS<float4,4> accum_color : register(t4);
Texture2DMS<float2,4> density : register(t5);
Texture2D<float4> aura : register(t6);
Texture2DMS<float4,4> layer : register(t7);
SamplerState image_sampler : register(s0);
SamplerComparisonState shadow_sampler : register(s1);

struct Output {
    float4 pos : SV_Position;
    float3 p : POSITION;
    float3 n : NORMAL;
    float4 color : COLOR;
    nointerpolation float3 finish_data : TEXCOORD;
};
static const float3 sun = float3(-0.48,-0.36,0.8);
float4 shadow(float3 p,uint j) {
    if (light_count) {
        float3 q = p-lights[j].p;
        return float4(q.xy*0.42,-q.z-radius*0.003,-q.z);
    }
    float3 q = (p-center)/radius;
    return float4(dot(q,float3(0.6,-0.8,0)),dot(q,float3(0.64,0.48,0.6)),0.5-dot(q,sun)*0.49,1);
}
float4 project(float3 p) {
    float3 q = p-eye;
    float z = dot(q,forward);
    return float4(dot(q,right_axis)*fx,dot(q,up_axis)*fy,lerp(z*0.25,z-near_clip,perspective),lerp(far_clip,z,perspective));
}
Output projectVertex(Record a) {
    Output o;
    o.p = a.p;
    o.n = a.n;
    o.pos = project(a.p);
    o.color = float4(float3((a.color>>16)&255,(a.color>>8)&255,a.color&255)/255,a.opacity);
    o.finish_data = float3(a.emission_factor,a.polish,a.width_px);
    return o;
}
StructuredBuffer<Record> shape : register(t8);
Record transformCopy(uint i,uint j) {
    Record a=records3[2*j], b=records3[2*j+1], f=shape[i];
    float3 x=a.n, y=b.p, z=b.n;
    float3 p=a.tip==0 ? f.p : f.n+(f.p-f.n)*a.tip;
    a.p+=x*p.x+y*p.y+z*p.z;
    a.n=normalize(cross(y,z)*f.n.x+cross(z,x)*f.n.y+cross(x,y)*f.n.z);
    return a;
}
Output instanceVertex(uint i:SV_VertexID,uint j:SV_InstanceID) { return projectVertex(transformCopy(i,j)); }
float4 shadowCopy(uint i:SV_VertexID,uint j:SV_InstanceID):SV_Position {
    return shadow(transformCopy(i,j).p,focus);
}

Output mesh(uint i:SV_VertexID) { return projectVertex(records3[i]); }
float4 shadowMesh(uint i:SV_VertexID):SV_Position { return shadow(records3[i].p,focus); }

// Only the three faces toward the viewer.
Record box(uint i,bool light) {
    Record a = records3[i/18];
    uint axis_name = (i/6)%3;
    uint k = i%6;
    float u = (k==1 || k==2 || k==4) ? 1 : -1;
    float v = (k==2 || k>=4) ? 1 : -1;
    float3 dir = light ? (light_count ? lights[focus].p-a.p : sun) : lerp(-forward*far_clip,eye-a.p,perspective);
    float s = dir[axis_name]>=0 ? 1 : -1;
    float3 b = float3(s,u,v);
    float3 n = float3(s,0,0);
    a.p += abs(a.n)*(axis_name==0 ? b : axis_name==1 ? b.zxy : b.yzx);
    a.n = axis_name==0 ? n : axis_name==1 ? n.zxy : n.yzx;
    return a;
}
Output cubes(uint i:SV_VertexID) { return projectVertex(box(i,false)); }
float4 shadowBox(uint i:SV_VertexID):SV_Position { return shadow(box(i,true).p,focus); }

Output lineVertex(uint i:SV_VertexID) {
    Record a = records3[i/6];
    Output o = projectVertex(a);
    float4 p = o.pos, q = project(a.n);
    if(p.w<near_clip && q.w<near_clip) { o.pos=float4(0,0,-1,1); return o; }
    if(p.w<near_clip) p=lerp(p,q,(near_clip-p.w)/(q.w-p.w));
    if(q.w<near_clip) q=lerp(q,p,(near_clip-q.w)/(p.w-q.w));
    float2 delta=(q.xy/q.w-p.xy/p.w)*size_hint*0.5;
    float extent=max(length(delta),0.0001);
    float2 d=delta/extent, n=float2(-d.y,d.x);
    float w=a.width_px*size_hint.y/1080;
    uint k=i%6;
    bool final_state=k==1 || k==2 || k==4;
    float side_len=(k==2 || k>=4) ? 1 : -1;
    float tip=min(w*4,extent*0.56);
    float2 offset=n*w*0.5*side_len+d*w*(final_state ? 0.42 : -0.42);
    if(a.tip==1 && final_state) offset-=d*tip;
    if(a.tip==2) offset=final_state ? 0 : n*side_len*tip*0.46-d*tip;
    o.pos=final_state || a.tip==2 ? q : p;
    o.pos.xy+=offset*2/size_hint*o.pos.w;
    o.pos.z-=lerp(far_clip*0.0005,near_clip*0.001,perspective);
    o.finish_data.y=-1;
    return o;
}

float visibility(float3 p,float3 n,uint j) {
    float4 s=shadow(p+n*radius*0.0025,j);
    float3 uv=s.xyz/s.w;
    if(s.w<=0 || any(abs(uv.xy)>1)) return 1;
    uv.xy=uv.xy*float2(0.5,-0.5)+0.5;
    // Receiver plane slope in shadow map coordinates. Compare each sample
    // with the plane at that point instead of using the center depth.
    float3 dx=ddx(uv), dy=ddy(uv);
    float det=dx.x*dy.y-dy.x*dx.y;
    float2 slope_at=abs(det)>1e-14 ? float2(dx.z*dy.y-dy.z*dx.y,dx.x*dy.z-dy.x*dx.z)/det : 0;
    float z=uv.z-(light_count ? 0.000035 : 0.00075)-min(0.001,length(slope_at)/1536);
    float vis=0;
    [unroll] for(int k=0;k<20;k++) {
        float2 d=float2(cos(k*2.4),sin(k*2.4))*sqrt(k+0.5)*1.38/1536;
        vis+=shadow_map.SampleCmpLevelZero(shadow_sampler,(clamp(uv.xy+d,0.0004,0.9996)+float2(j%2,j/2))*0.5,z+dot(d,slope_at));
    }
    return vis/20;
}
float3 illuminate(Output a) {
    if(a.finish_data.y<0) return a.color.rgb;
    float3 v=normalize(lerp(-forward*far_clip,eye-a.p,perspective));
    float3 n=normalize(a.n);
    if(dot(n,v)<0) n=-n;
    float vis=1;
    [branch] if(shadows) vis=visibility(a.p,n,0);
    float3 light=float3(0.40,0.44,0.52)+0.1*n.z;
    light+=saturate(dot(n,sun))*(light_count ? 0.27 : 0.62*vis)+0.075;
    float specular=pow(saturate(dot(n,normalize(sun+v))),36)*0.58;
    for(uint j=0;j<light_count;j++) {
        float3 l=lights[j].p-a.p;
        float increment=1;
        if(j==0) increment=vis;
        else if(shadows && j<4) increment=visibility(a.p,n,j);
        float pot=lights[j].power/(1+dot(l,l))*(0.08+0.92*increment);
        l=normalize(l);
        light+=lights[j].color*pot*saturate(dot(l,n));
        specular+=pot*pow(saturate(dot(n,normalize(l+v))),48);
    }
    // Cool rim light from above and warm fill from below.
    float border=pow(1-saturate(dot(n,v)),2.5)*saturate(dot(n,0.72*right_axis+0.7*up_axis));
    light+=float3(0.08,0.035,0.01)*saturate(-n.z);
    float value_type=round(a.finish_data.z);
    float3 reflection=reflect(-v,n);
    float fresnel=pow(1-saturate(dot(n,v)),3);
    float3 sky=lerp(float3(.07,.10,.17),float3(.68,.83,1),smoothstep(-.3,.8,reflection.z));
    float band=exp(-abs(reflection.z-.36)*15)+0.6*exp(-abs(reflection.z+.31)*32);
    if(value_type==5) {
        float grain=sin(33*a.p.y+15*a.p.z+3*sin(1.8*a.p.x+2*a.p.y)+sin(a.p.z*37));
        a.color.rgb*=.90+.09*grain+.04*sin(4*grain);
    }
    float3 rgb=float3(0.27,0.38,0.55)*border+a.color.rgb*(light+0.5*a.finish_data.x)+a.finish_data.y*(specular+0.24*pow(1-saturate(dot(n,v)),3));
    if(value_type==1) rgb=a.color.rgb*(.38+1.1*sky)+.46*band+.5*specular;
    if(value_type==2 || value_type==6) rgb=lerp(rgb,sky,.23+.65*fresnel)+band*.25+specular*.55;
    if(value_type==4) rgb+=.13*band+.13*fresnel;
    if(fog>0) rgb=lerp(rgb,ambient==1 ? float3(.74,.85,.96) : float3(.26,.33,.46),
                          1-exp(-fog*max(0,dot(a.p-eye,forward)/far_clip-.53)));
    rgb=lerp(rgb,a.color.rgb,saturate(a.finish_data.x));
    return min(rgb,0.82)+0.18*(1-exp(-max(rgb-0.82,0)/0.18));
}
// Base alpha stores emission. Depth supplies coverage.
float4 opaque(Output a):SV_Target { return float4(illuminate(a),a.finish_data.x); }
float4 first_layer(Output a):SV_Target { return float4(illuminate(a),a.color.a); }
struct Blend { float4 color:SV_Target0; float2 thickness:SV_Target1; };
Blend transparent(Output a) {
    Blend m;
    float z=rcp(max(0.001,a.pos.w)*far_clip);
    float w=a.color.a*(glass==2 ? 1.0 : exp2(clamp(12*(1-z),-8,8)));
    float3 col;
    [branch] if(a.finish_data.x>0 && a.finish_data.z==7)
        col=a.color.rgb*(.88+.12*abs(dot(a.n,sun)));
    else col=illuminate(a);
    m.color=float4(col*w,w);
    m.thickness=float2(-log2(max(0.0001,1-a.color.a)),a.finish_data.x*w);
    return m;
}

float4 screen_quad(uint i:SV_VertexID):SV_Position {
    return float4(i==1 ? 3 : -1,i==2 ? 3 : -1,0,1);
}
float4 bloom(float4 p:SV_Position):SV_Target {
    float3 c=0;
    [unroll] for(int y=0;y<4;y++) [unroll] for(int x=0;x<4;x++) {
        int2 q=int2(p.xy)*4+int2(x,y);
        float4 a=base.Load(q,0);
        float3 light=a.rgb*a.a;
        if(glass) {
            float2 e=density.Load(q,0);
            float4 s=accum_color.Load(q,0);
            light=lerp(light,s.rgb*min(.10,e.y/max(.00001,s.a))/max(.00001,s.a),1-exp2(-e.x));
        }
        c+=light;
    }
    return float4(c/16,1);
}
float occlusion(int2 p,float z) {
    float t=0;
    // Opposite sample pairs keep inclined planes from darkening.
    [unroll] for(int k=0;k<6;k++) {
        float2 d=float2(cos(k*2.4),sin(k*2.4))*(k+1)*size_hint.y/370;
        float2 v=float2(depth_samples.Load(p+int2(d),0),depth_samples.Load(p-int2(d),0));
        float2 delta=(z-v)/max(1-z,0.000001);
        t+=saturate((delta.x+delta.y)*27-0.03)*saturate(1-max(abs(delta.x),abs(delta.y))*7);
    }
    return 1-t*0.049;
}
float4 finish(float4 pos:SV_Position):SV_Target {
    int2 p=int2(pos.xy);
    float4 c=0;
    float z=depth_samples.Load(p,0);
    float ao=z<1 ? occlusion(p,z) : 1;
    [unroll] for(int i=0;i<4;i++) {
        float4 a=base.Load(p,i);
        float4 b=float4(a.rgb*ao,depth_samples.Load(p,i)<1 ? 1 : 0);
        if(glass) {
            float4 s=accum_color.Load(p,i);
            float2 padding=density.Load(p,i);
            float opacity=1-exp2(-padding.x);
            float emission=saturate(padding.y/max(0.00001,s.a));
            float4 in_front=0;
            if(glass==2) {
                in_front=layer.Load(p,i);
                s-=float4(in_front.rgb,1)*in_front.a;
                opacity=saturate((opacity-in_front.a)/max(1-in_front.a,0.00001));
                if(s.a<0.0001) opacity=0;
            }
            float3 hue=saturate(s.rgb/max(0.000001,s.a));
            float3 addLight=1-(1-b.rgb)*exp(-hue*opacity*(1.25+emission*2.1));
            b=lerp(b,float4(hue,1),opacity);
            b.rgb=lerp(b.rgb,addLight,saturate(emission*4));
            b=lerp(b,float4(in_front.rgb,1),in_front.a);
        }
        c+=b*0.25;
    }
    float2 uv=pos.xy/size_hint;
    float level=log2(size_hint.y/1080);
    float3 halo=aura.SampleLevel(image_sampler,uv,2.5+level).rgb*0.23+
                aura.SampleLevel(image_sampler,uv,4+level).rgb*0.42+
                aura.SampleLevel(image_sampler,uv,5.5+level).rgb*0.62;
    c.rgb+=halo*(1-saturate(c.rgb));
    c.a=max(c.a,max(c.r,max(c.g,c.b)));
    if(ambient!=0) {
        float3 backgroundRGB=ambient==1 ? lerp(float3(.23,.54,.87),float3(.93,.95,.97),smoothstep(0,.86,uv.y)) :
            float3(.055,.065,.1)+float3(.15,.18,.24)*exp(-4*dot(uv-.5,uv-.5));
        c.rgb+=backgroundRGB*(1-c.a);
        c.a=1;
    }
    return c;
}
