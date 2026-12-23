---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings.StereoRenderingMode.SinglePassInstanced.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings.StereoRenderingMode.SinglePassInstanced.html"
source_sha256: 93b59bd40d93557849280b7013aa6e16ba2a2bb3c728f9c395c03aca8cf4dfff
---

# [XRSettings.StereoRenderingMode](XR.XRSettings.StereoRenderingMode.md).SinglePassInstanced

## Declaration

```csharp

```

### Description

This is an optimized version of the [XRSettings.StereoRenderingMode.SinglePass](XR.XRSettings.StereoRenderingMode.SinglePass.md) mode.

The scene graph is only traversed once and a single instanced draw call is issued for each render node, thus reducing the bandwidth required to render the scene.
Scene culling and shadow map rendering is shared between both eyes.
The main render target must be an array of render targets.
Special hardware support is required for this mode to run.
Refer to the [manual](../Manual/SinglePassStereoRendering.md) for how to get the most out of instanced rendering.
Additional resources: [XRSettings.stereoRenderingMode](XR.XRSettings-stereoRenderingMode.md).
