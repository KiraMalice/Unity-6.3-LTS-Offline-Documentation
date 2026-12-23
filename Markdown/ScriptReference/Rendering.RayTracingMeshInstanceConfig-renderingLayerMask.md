---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig-renderingLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig-renderingLayerMask.html"
source_sha256: 04f1789a53bedb30bf8334b7683d7a70eab43e253625e5b781ba4cd996b5e9f0
---

# [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md).renderingLayerMask

## Declaration

```csharp
public uint renderingLayerMask;
```

### Description

A mask that you can access in HLSL with `unity_RenderingLayer` built-in shader uniform.

```csharp
uniform float4 unity_RenderingLayer;

// HLSL usage example:
uint renderingLayerMask = asuint(unity_RenderingLayer.x);
```
