---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-renderingPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-renderingPath.html"
source_sha256: ce7ac6d8c2b90e0d19056a40cfba1f062134174affdc688091e4a788795f09e1
---

# [Camera](Camera.md).renderingPath

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public RenderingPath renderingPath;
```

### Description

The rendering path that should be used, if possible.

In some situations, it may not be possible to use the rendering path specified,
In this case the renderer automatically uses a different path; for example, if the
underlying GPU/platform does not support the requested one, or some other situation causes a fallback.  
  
For this reason, we also provide the read-only property [actualRenderingPath](Camera-actualRenderingPath.md), which allows you to discover which path is actually being used.  
  
Additional resources: [actualRenderingPath](Camera-actualRenderingPath.md), [RenderingPath](RenderingPath.md).
