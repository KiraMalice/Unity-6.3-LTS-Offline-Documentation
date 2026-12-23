---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingResults-transformsChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingResults-transformsChanged.html"
source_sha256: 591e964d2e586c91f22f81de7d609fcdfe8b54b5a5ca4896a2bd456814ff6eae
---

# [RayTracingInstanceCullingResults](Rendering.RayTracingInstanceCullingResults.md).transformsChanged

## Declaration

```csharp
public bool transformsChanged;
```

### Description

This property is true if a Renderer in the Scene changed its Transform during the last frame. Renderers that use Ray Tracing Mode Off are not taken into account.

The property can be used for example to reset the convergence during path tracing if the user moved a Renderer in the Editor.
