---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-actualRenderingPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-actualRenderingPath.html"
source_sha256: 86b085f6dbfe3eda47bdeb4aff7d1f4580b754740e417f704d824edae7c65dc2
---

# [Camera](Camera.md).actualRenderingPath

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public RenderingPath actualRenderingPath;
```

### Description

The rendering path that is currently being used (Read Only).

The actual rendering path might be different from the user-specified [renderingPath](Camera-renderingPath.md) if the underlying GPU/platform does not support the requested one, or some other situation causes a fallback (for example, if deferred rendering is not supported with orthographic projection cameras).  
  
Additional resources: [renderingPath](Camera-renderingPath.md), [RenderingPath](RenderingPath.md).
