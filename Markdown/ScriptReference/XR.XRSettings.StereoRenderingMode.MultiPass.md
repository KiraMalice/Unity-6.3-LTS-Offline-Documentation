---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings.StereoRenderingMode.MultiPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings.StereoRenderingMode.MultiPass.html"
source_sha256: a5371d5924f735a21fe9225a5f2f98c5cd0d79c35daab9d813935cf37457a12f
---

# [XRSettings.StereoRenderingMode](XR.XRSettings.StereoRenderingMode.md).MultiPass

## Declaration

```csharp

```

### Description

This is the reference stereo rendering path for VR.

The scene graph is traversed twice, rendering one eye at a time.
Scene culling and shadow map rendering can be shared between both eyes.
If the device hardware does not support other rendering modes, Unity will fall back to this stereo rendering mode.  
  
Additional resources: [XRSettings.stereoRenderingMode](XR.XRSettings-stereoRenderingMode.md).
