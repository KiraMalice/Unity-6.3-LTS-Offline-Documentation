---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-occlusionMaskScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-occlusionMaskScale.html"
source_sha256: c6a54407dbf618e04118993035686515e9ea597b2c236fad56574a29ef088d87
---

# [XRSettings](XR.XRSettings.md).occlusionMaskScale

## Declaration

```csharp
public static float occlusionMaskScale;
```

### Description

A scale applied to the standard occulsion mask for each platform.

Occlusion masks are used to increase performance by not rendering to pixels that cannot be seen through the XR headset. Some post-processing effects require data from pixels that cannot be seen through the XR headset's restricted field of vision (blur effects, for example) in order to avoid visual artifacts and other display errors. This property scales up the occlusion mask to ensure pixels outside of the XR headset's field of vision are rendered to, allowing post-processing effects to access the required texture data. Scaling up the occlusion mask will incur a performance penalty on the GPU due to the extra pixels being rendered.
