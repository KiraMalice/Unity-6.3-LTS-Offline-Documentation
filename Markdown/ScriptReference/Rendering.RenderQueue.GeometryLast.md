---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderQueue.GeometryLast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderQueue.GeometryLast.html"
source_sha256: 084c13bd25b6426956a26736b794e4ab98eb7d08f2225941ecdf85afde5e96e5
---

# [RenderQueue](Rendering.RenderQueue.md).GeometryLast

## Declaration

```csharp

```

### Description

The last render queue that is treated as opaque. This value corresponds to a render queue of 2500.

Render queues in [0, GeometryLast] range are treated as opaque objects (sorted based on [Camera.opaqueSortMode](Camera-opaqueSortMode.md) to reduce render state changes), whereas queues in [GeometryLast+1, 5000] range are treated as semitransparent objects (sorted based on [Camera.transparencySortMode](Camera-transparencySortMode.md), typically back-to-front).  
  
Additional resources: [Material.renderQueue](Material-renderQueue.md), [Shader.renderQueue](Shader-renderQueue.md), [subshader tags](../Manual/SL-SubShaderTags.md).
