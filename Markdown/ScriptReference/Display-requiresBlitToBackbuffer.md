---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Display-requiresBlitToBackbuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Display-requiresBlitToBackbuffer.html"
source_sha256: 04127794ebdde7cf915812cc5bb9093691399c3422c9075f2e8c5a1130770773
---

# [Display](Display.md).requiresBlitToBackbuffer

## Declaration

```csharp
public bool requiresBlitToBackbuffer;
```

### Description

True when the back buffer requires an intermediate texture to render.

This property indicates whether the back buffer requires an intermediate render texture and a blit to render. For example, when you are using linear color space and the back buffer does not support automatic conversion to sRGB.
