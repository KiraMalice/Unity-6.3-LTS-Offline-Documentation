---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VRTextureUsage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VRTextureUsage.html"
source_sha256: c99d2ea77967fcb023f0239c1d8f65fd1e9d94017b436a69c83dfc6e78aa9a92
---

# VRTextureUsage

enumeration

## Declaration

```csharp

```

### Description

This enum describes how the [RenderTexture](RenderTexture.md) is used as a VR eye texture. Instead of using the values of this enum manually, use the value returned by [eyeTextureDesc](XR.XRSettings-eyeTextureDesc.md) or other VR functions returning a [RenderTextureDescriptor](RenderTextureDescriptor.md).

### Properties

| Property | Description |
| --- | --- |
| [None](VRTextureUsage.None.md) | The RenderTexture is not a VR eye texture. No special rendering behavior will occur. |
| [OneEye](VRTextureUsage.OneEye.md) | This texture corresponds to a single eye on a stereoscopic display. |
| [TwoEyes](VRTextureUsage.TwoEyes.md) | This texture corresponds to two eyes on a stereoscopic display. This will be taken into account when using Graphics.Blit and other rendering functions. |
| [DeviceSpecific](VRTextureUsage.DeviceSpecific.md) | The texture used by an external XR provider. The provider is responsible for defining the texture's layout and use. |
