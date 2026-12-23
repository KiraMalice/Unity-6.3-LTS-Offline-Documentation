---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-SurfaceShaderExamples-ToonRamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-SurfaceShaderExamples-ToonRamp.html"
source_sha256: 302012af940ed727d01378980f396de85b056d8abadbf03649b345f7e293bc1c
---

# Toon shading Surface Shader example in the Built-In Render Pipeline

The following example shows a “Ramp” lighting model that uses a Texture ramp to define how surfaces respond to the angles between the light and the normal. This can be used for a variety of effects, and is especially effective when used with **Toon** lighting.

```
    ...ShaderLab code...
    CGPROGRAM
    #pragma surface surf Ramp

    sampler2D _Ramp;

    half4 LightingRamp (SurfaceOutput s, half3 lightDir, half atten) {
        half NdotL = dot (s.Normal, lightDir);
        half diff = NdotL * 0.5 + 0.5;
        half3 ramp = tex2D (_Ramp, float2(diff)).rgb;
        half4 c;
        c.rgb = s.Albedo * _LightColor0.rgb * ramp * atten;
        c.a = s.Alpha;
        return c;
    }

    struct Input {
        float2 uv_MainTex;
    };
    
    sampler2D _MainTex;
    
    void surf (Input IN, inout SurfaceOutput o) {
        o.Albedo = tex2D (_MainTex, IN.uv_MainTex).rgb;
    }
    ENDCG
    ...ShaderLab code...
```

Here’s how it looks like with a Texture and without a Texture, with one directional Light in the Scene:

![Shader using both a lighting ramp texture and a diffuse texture.](../../uploads/Main/SurfaceShaderToonRamp.jpg)
![Shader using only a lighting ramp texture.](../../uploads/Main/SurfaceShaderToonRampNoTex.jpg)

![A lighting ramp texture example.](../../uploads/Main/SurfaceShaderToonRampItself.png)


A lighting ramp texture example.
