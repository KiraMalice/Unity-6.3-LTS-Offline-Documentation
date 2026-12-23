---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-dynamicGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-dynamicGeometry.html"
source_sha256: 516081745515fba00a4bcfa200c8e84256f6dc6c5e6fca21337676570ba6540e
---

**Method group is Obsolete**

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).dynamicGeometry

## Declaration

```csharp
Obsolete 

public bool dynamicGeometry;
```

### Description

Whether Unity considers the geometry animated or not.

Set this value to `true` if geometry is being animated. For example, when a compute shader on the GPU animates the geometry, then the acceleration structure associated with the geometry rebuilds every frame.
