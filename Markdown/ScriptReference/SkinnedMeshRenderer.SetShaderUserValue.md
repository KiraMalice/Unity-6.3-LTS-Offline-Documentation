---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer.SetShaderUserValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer.SetShaderUserValue.html"
source_sha256: c67e98044414164bc3de52a4ae1b94d28dea9de676e3ac09b4bf681a2f0adb26
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).SetShaderUserValue

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public void SetShaderUserValue(uint v);
```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The integer to assign to the renderer as a custom value to be used in shaders. |

### Description

Assign a custom value to this renderer.

The `SetShaderUserValue` method assigns a custom integer value to a renderer. You can then access the value in your shaders as the `unity_RendererUserValue` variable.
You can use this method to change how a shader draws each renderer, without using different materials or additional CPU time.  
  
**Note**: The value of the `unity_RendererUserValue` shader variable will always be 0 in the following situations:

- The shader is written for the Built-In Render Pipeline.
- When baking lightmaps or light probes.

**Note**: The value is not serialized, so it is not saved to the asset and resets when the object is reloaded.  
  
Additional resources: [SkinnedMeshRenderer.GetShaderUserValue](SkinnedMeshRenderer.GetShaderUserValue.md).  
  
The following code sample creates a [MonoBehaviour](MonoBehaviour.md) to assign a specific color value on a renderer by encoding it in a `uint`.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

[ExecuteAlways]
public class PerRendererColor : MonoBehaviour
{
    public Color color = Color.white;

    private SkinnedMeshRenderer m_Renderer;

    void Start()
    {
        m_Renderer = GetComponent<SkinnedMeshRenderer>();
    }

    void Update()
    {
        if (m_Renderer)
        {
            Color32 colorb = color;
            uint packedColor = (uint)colorb.r | ((uint)colorb.g << 8) | ((uint)colorb.b << 16);
            m_Renderer.SetShaderUserValue(packedColor);
        }
    }
}
```

The corresponding shader code unpacks the unsigned integer into an RGB float triplet in the fragment shader.

```csharp
// This shader fills the mesh shape with the color packed in the renderer's user value.
Shader "Example/URPUnlitUserValue"
{
    Properties
    { }

    SubShader
    {
        Tags { "RenderType" = "Opaque" "RenderPipeline" = "UniversalPipeline" }

        Pass
        {
            HLSLPROGRAM
            #pragma vertex vert
            #pragma fragment frag

            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"

            struct Attributes
            {
                float4 positionOS   : POSITION;
            };

            struct Varyings
            {
                float4 positionHCS  : SV_POSITION;
            };

            Varyings vert(Attributes IN)
            {
                Varyings OUT;
                OUT.positionHCS = TransformObjectToHClip(IN.positionOS.xyz);
                return OUT;
            }

            half4 frag() : SV_Target
            {
                // Decoding the user value color and returning it.
                uint3 c = uint3(unity_RendererUserValue & 0xFF, (unity_RendererUserValue >> 8) & 0xFF, (unity_RendererUserValue >> 16) & 0xFF);
                return half4(half3(c) / 255.0f, 1.0f);
            }
            ENDHLSL
        }
    }
}
```
