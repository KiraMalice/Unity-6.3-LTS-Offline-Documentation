---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingTest-layerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingTest-layerMask.html"
source_sha256: 15f68d4cb292b747eeaa3646264da21db0549af06034d51bb40d1eebfba6ff29
---

# [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md).layerMask

## Declaration

```csharp
public int layerMask;
```

### Description

A value that indicates which layers are accepted by this testing configuration.

If a Renderer's layer is not matching the layer mask then the test fails.  
  
If all layers are accepted, use -1 for this value.
