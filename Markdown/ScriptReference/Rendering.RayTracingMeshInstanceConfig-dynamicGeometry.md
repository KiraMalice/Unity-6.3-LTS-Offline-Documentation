---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig-dynamicGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig-dynamicGeometry.html"
source_sha256: 8f13e89092f123a332b46a798fa84f5caad53416b9037d23b3b86f7650a52cf5
---

**Method group is Obsolete**

# [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md).dynamicGeometry

## Declaration

```csharp
Obsolete 

public bool dynamicGeometry;
```

### Description

Whether Unity considers the geometry animated or not.

Set this value to `true` if geometry is being animated. For example, when a compute shader on the GPU animates the geometry, then the acceleration structure associated with the geometry rebuilds every frame.
