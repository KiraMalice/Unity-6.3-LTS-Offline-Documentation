---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem-occlusionMaskScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem-occlusionMaskScale.html"
source_sha256: 00f0054c51571154d61ab47db3477816c509e6479e40f5f6cb8d9e237e058b29
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).occlusionMaskScale

## Declaration

```csharp
public float occlusionMaskScale;
```

### Description

A scale applied to the standard occulsion mask.

This property scales up the occlusion mask to allow pixels outside of the XR headset's field of vision are rendered to, allowing effects to access the required texture data. Scaling up the occlusion mask could incur a performance penalty on the GPU due to the extra pixels being rendered.
