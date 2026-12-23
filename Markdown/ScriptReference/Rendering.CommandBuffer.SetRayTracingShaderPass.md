---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingShaderPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingShaderPass.html"
source_sha256: b4399da17aace8aba6d3e3fb2e482d624113053e016c6c8cfe691dc74d112055
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingShaderPass

## Declaration

```csharp
public void SetRayTracingShaderPass(Rendering.RayTracingShader rayTracingShader,
string passName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | [RayTracingShader](Rendering.RayTracingShader.md) to set parameter for. |
| passName | The Shader Pass to use when executing ray tracing shaders. |

### Description

Adds a command to select which Shader Pass to use when executing ray/geometry intersection shaders.

This name is specified in the ShaderLab shaders used by Materials applied to Renderers used in ray tracing. If a shader doesn't have a Shader Pass with the specified name, then no ray/geometry intersection code is executed. This method must be called before calling [CommandBuffer.DispatchRays](Rendering.CommandBuffer.DispatchRays.md).  
  
The Shader Pass code can include optional closest hit or any hit shaders.  
  
For procedural ray-traced geometries, an intersection shader must be authored. The engine code will automatically enable a keywork named `RAY_TRACING_PROCEDURAL_GEOMETRY` if the geometry is proceduraly ray-traced.

```csharp
SubShader
{
    Pass
    {
        // CommandBuffer.SetRayTracingShaderPass must use this name in order to execute the ray tracing shaders from this Pass.
        Name "Test"

        Tags{ "LightMode" = "RayTracing" }

        HLSLPROGRAM

        #pragma multi_compile_local RAY_TRACING_PROCEDURAL_GEOMETRY

        #pragma raytracing test

        struct AttributeData
        {
            float2 barycentrics;
        };

        struct RayPayload
        {
            float4 color;
        };

#if RAY_TRACING_PROCEDURAL_GEOMETRY
        [shader("intersection")]
        void IntersectionMain()
        {
            AttributeData attr;
            attr.barycentrics = float2(0, 0);
            ReportHit(0, 0, attr);
        }
#endif

        [shader("closesthit")]
        void ClosestHitMain(inout RayPayload payload : SV_RayPayload, AttributeData attribs : SV_IntersectionAttributes)
        {
            payload.color = float4(1, 0, 0, 1);
        }

        ENDHLSL
    }
}
```
