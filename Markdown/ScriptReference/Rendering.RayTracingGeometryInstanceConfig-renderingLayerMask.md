---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-renderingLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-renderingLayerMask.html"
source_sha256: e622ccdc49b60ca6e7c0261ff206cd94edcd5846416897cc86361be9518e1e2b
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).renderingLayerMask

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
