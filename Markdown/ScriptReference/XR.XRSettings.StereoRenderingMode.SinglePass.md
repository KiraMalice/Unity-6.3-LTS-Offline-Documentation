---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings.StereoRenderingMode.SinglePass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings.StereoRenderingMode.SinglePass.html"
source_sha256: e012bce895ac75bdd65f57034967d124fede7b3ee4bfaa54c3545cee555d62e1
---

# [XRSettings.StereoRenderingMode](XR.XRSettings.StereoRenderingMode.md).SinglePass

## Declaration

```csharp

```

### Description

This is a faster rendering path for VR than [XRSettings.StereoRenderingMode.MultiPass](XR.XRSettings.StereoRenderingMode.MultiPass.md).

The speed boost is achieved by traversing the scene graph only once while issuing two draw calls for each render node.
The main render target must be a double wide render target.
Scene culling and shadow map rendering is shared between both eyes.  
  
Additional resources: [XRSettings.stereoRenderingMode](XR.XRSettings-stereoRenderingMode.md).
