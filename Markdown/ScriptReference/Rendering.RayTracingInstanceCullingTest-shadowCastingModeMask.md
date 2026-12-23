---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingTest-shadowCastingModeMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingTest-shadowCastingModeMask.html"
source_sha256: c90c6cd65513799ac4fc07328a9f5ba1e3af33f7d6a04b78bcf82e9dec1bf8d3
---

# [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md).shadowCastingModeMask

## Declaration

```csharp
public int shadowCastingModeMask;
```

### Description

A value that indicates which [ShadowCastingMode](Rendering.ShadowCastingMode.md) values are acccepted by this testing configuration.

If a Renderer's [ShadowCastingMode](Rendering.ShadowCastingMode.md) is not matching this mask then the test fails.  
  
If all [ShadowCastingMode](Rendering.ShadowCastingMode.md) values are accepted then use -1 for this value.
