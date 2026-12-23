---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/built-in-shader-examples-single-color.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/built-in-shader-examples-single-color.html"
source_sha256: ff362df7214c4077bb3c61125bf62f58a0e2de8f7d2ad9e8738475d6bc5a2edc
---

# Single color shader example in the Built-In Render Pipeline

![A cat-like character rendered using a single color, to create a silhouette.](../../uploads/SL/ExampleSingleColor.png)


A cat-like character rendered using a single color, to create a silhouette.

```
Shader "Unlit/SingleColor"
{
    Properties
    {
        // Color property for material inspector, default to white
        _Color ("Main Color", Color) = (1,1,1,1)
    }
    SubShader
    {
        Pass
        {
            HLSLPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            
            // vertex shader
            // this time instead of using "appdata" struct, just spell inputs manually,
            // and instead of returning v2f struct, also just return a single output
            // float4 clip position
            float4 vert (float4 vertex : POSITION) : SV_POSITION
            {
                return mul(UNITY_MATRIX_MVP, vertex);
            }
            
            // color from the material
            fixed4 _Color;

            // pixel shader, no inputs needed
            fixed4 frag () : SV_Target
            {
                return _Color; // just return it
            }
            ENDHLSL
        }
    }
}
```
