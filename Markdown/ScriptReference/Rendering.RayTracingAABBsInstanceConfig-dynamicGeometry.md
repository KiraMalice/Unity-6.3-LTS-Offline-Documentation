---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig-dynamicGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig-dynamicGeometry.html"
source_sha256: fa2e3bb67fb7b10c769d64b664cab45a5addd7c4b7da3ec0515c5c08ed0eb59f
---

# [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md).dynamicGeometry

## Declaration

```csharp
public bool dynamicGeometry;
```

### Description

Whether the data in [RayTracingAABBsInstanceConfig.aabbBuffer](Rendering.RayTracingAABBsInstanceConfig-aabbBuffer.md) is dynamic.

If the data is dynamic and changes frequently, Unity rebuilds the acceleration structure of the geometry referenced by this ray tracing instance configuration every frame.
