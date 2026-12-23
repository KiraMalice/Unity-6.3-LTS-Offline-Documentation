---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem-scaleOfAllRenderTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem-scaleOfAllRenderTargets.html"
source_sha256: 44ab1e40d478c5a4698103877ed98a86239246572e8ad8c16e298ad28a54d073
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).scaleOfAllRenderTargets

## Declaration

```csharp
public float scaleOfAllRenderTargets;
```

### Description

Controls the size of the textures submitted to the display as a multiplier of the display's default resolution.

A value of 1.0 uses the default texture resolution specified by the display provider. Values less than 1.0 use lower resolution textures, which might improve performance at the expense of a less sharp image. Values greater than 1.0 use higher resolution textures, resulting in a potentially sharper image at a cost to performance and increased memory usage.  
  
When this property changes, textures are always reallocated, which can negatively impact performance. To dynamically change texture resolution on the fly, consider using [XRDisplaySubsystem.scaleOfAllViewports](XR.XRDisplaySubsystem-scaleOfAllViewports.md).
