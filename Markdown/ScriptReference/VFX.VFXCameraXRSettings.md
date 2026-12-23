---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXCameraXRSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXCameraXRSettings.html"
source_sha256: cff57a1d05b63f30b4529d52432923a320ec2dd1c908da529d8070019a026e08
---

# VFXCameraXRSettings

struct in
UnityEngine.VFX

## Declaration

```csharp

```

### Description

Represents settings that specify how the Visual Effect Graph should handle an XR Camera.

### Properties

| Property | Description |
| --- | --- |
| [viewCount](VFX.VFXCameraXRSettings-viewCount.md) | The number of views to render in the pass. In Unity, there are different methods of rendering a Camera in XR. For multiple pass rendering, viewTotal is 2 and viewCount will be 1. For other XR rendering methods, both viewTotal and viewCount are 2. |
| [viewOffset](VFX.VFXCameraXRSettings-viewOffset.md) | Indicates where to start rendering views in this pass. Currently, the Visual Effect Graph uses this for multiple pass XR rendering. In this case, the first pass value is 0 and the second pass is 1. For other XR rendering methods, this is 0. |
| [viewTotal](VFX.VFXCameraXRSettings-viewTotal.md) | The number of views the camera has in total. For a normal Camera, this is 1. For a Camera in XR, this is 2. |
