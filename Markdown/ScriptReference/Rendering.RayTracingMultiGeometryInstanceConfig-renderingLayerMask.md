---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-renderingLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-renderingLayerMask.html"
source_sha256: d5ed095fc76adac93000b95723735c86d4cbba9225da9b04cae0fc4e39a26ec8
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).renderingLayerMask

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
