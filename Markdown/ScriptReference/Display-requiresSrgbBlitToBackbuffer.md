---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Display-requiresSrgbBlitToBackbuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Display-requiresSrgbBlitToBackbuffer.html"
source_sha256: b86a6f9939af21baa6cdbde531018f0a8004a0e4a033377c959434f751880c43
---

# [Display](Display.md).requiresSrgbBlitToBackbuffer

## Declaration

```csharp
public bool requiresSrgbBlitToBackbuffer;
```

### Description

True when doing a blit to the back buffer requires manual color space conversion.

This property indicates whether the back buffer requires manual color space conversion from linear color space to sRGB in order to blit to it. The back buffer requires this if you are using linear color space and the back buffer does not support automatic conversion to sRGB.
