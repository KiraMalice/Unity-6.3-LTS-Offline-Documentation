---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.RenderTargetBarrier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.RenderTargetBarrier.html"
source_sha256: f49c27452fe4b749d3ffa001d0163741ee99792af69ad4e5e137f17110a845b0
---

# [GL](GL.md).RenderTargetBarrier

## Declaration

```csharp
public static void RenderTargetBarrier();
```

### Description

Resolves the render target for subsequent operations sampling from it.

At the moment the advanced OpenGL blend operations are the only case requiring this barrier.  
  
Additional resources: [BlendOp](Rendering.BlendOp.md).
