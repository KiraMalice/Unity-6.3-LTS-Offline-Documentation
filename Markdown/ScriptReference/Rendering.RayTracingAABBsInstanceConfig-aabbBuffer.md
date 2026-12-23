---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig-aabbBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig-aabbBuffer.html"
source_sha256: 8beb1c4c570a39ab9494f0ef745df9ae895f49d10ea2586586d919b3afb15a09
---

# [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md).aabbBuffer

## Declaration

```csharp
public GraphicsBuffer aabbBuffer;
```

### Description

The [GraphicsBuffer](GraphicsBuffer.md) that defines a list of axis-aligned bounding boxes (AABBs).

To define an AABB, use a list of float values in the following order: minX, minY, minZ, maxX, maxY, maxZ.
