---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXCameraXRSettings-viewOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXCameraXRSettings-viewOffset.html"
source_sha256: 67d09f241921f9ed4d8e0002c5be5485ca8891d9a4edc71359be9701e36faf51
---

# [VFXCameraXRSettings](VFX.VFXCameraXRSettings.md).viewOffset

## Declaration

```csharp
public uint viewOffset;
```

### Description

Indicates where to start rendering views in this pass. Currently, the Visual Effect Graph uses this for multiple pass XR rendering. In this case, the first pass value is 0 and the second pass is 1. For other XR rendering methods, this is 0.
