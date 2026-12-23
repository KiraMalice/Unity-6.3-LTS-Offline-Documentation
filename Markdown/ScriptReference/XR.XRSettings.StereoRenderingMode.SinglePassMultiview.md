---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings.StereoRenderingMode.SinglePassMultiview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings.StereoRenderingMode.SinglePassMultiview.html"
source_sha256: c456c3b8554271634f2d58603f88fb8653782c9a37da3283b3f9184a1cf9f7aa
---

# [XRSettings.StereoRenderingMode](XR.XRSettings.StereoRenderingMode.md).SinglePassMultiview

## Declaration

```csharp

```

### Description

This is a OpenGL optimized version of the [XRSettings.StereoRenderingMode.SinglePassInstanced](XR.XRSettings.StereoRenderingMode.SinglePassInstanced.md) mode.

The scene graph is only traversed once and a single instanced draw call is issued for each render node, thus reducing the bandwidth required to render the scene.
Scene culling and shadow map rendering is shared between both eyes.
The main render target must be an array of render targets.
Special hardware support is required for this mode to run. Depending on their graphics capabilities, certain GPUs will run this stereo rendering mode and others will run [XRSettings.StereoRenderingMode.SinglePassInstanced](XR.XRSettings.StereoRenderingMode.SinglePassInstanced.md). GPUs that support neither of those modes will fall back to [XRSettings.StereoRenderingMode.MultiPass](XR.XRSettings.StereoRenderingMode.MultiPass.md).
Refer to the [manual](../Manual/SinglePassStereoRendering.md) for how to get the most out of instanced rendering.
Additional resources: [XRSettings.stereoRenderingMode](XR.XRSettings-stereoRenderingMode.md).
