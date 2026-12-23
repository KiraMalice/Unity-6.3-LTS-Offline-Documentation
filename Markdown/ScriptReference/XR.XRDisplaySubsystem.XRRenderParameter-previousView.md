---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRRenderParameter-previousView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRRenderParameter-previousView.html"
source_sha256: 31bfebe891e87f174042b9cdabed90b9ce39b05852b3a9906d3043f0b1b9f05a
---

# [XRDisplaySubsystem.XRRenderParameter](XR.XRDisplaySubsystem.XRRenderParameter.md).previousView

## Declaration

```csharp
public Matrix4x4 previousView;
```

### Description

Previous frame view matrix for use in motion vector calculation. Use [XRDisplaySubsystem.XRRenderParameter.isPreviousViewValid](XR.XRDisplaySubsystem.XRRenderParameter-isPreviousViewValid.md) to determine if previous view is valid for use. When late latching is enabled, previous view is also adjusted for late latching.
