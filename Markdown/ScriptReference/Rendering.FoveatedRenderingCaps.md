---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.FoveatedRenderingCaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.FoveatedRenderingCaps.html"
source_sha256: a340b02f797eb0a180c8d6b760cbc2a878d11144c882cc6ca76c6c82bbac5c5f
---

# FoveatedRenderingCaps

enumeration

## Declaration

```csharp

```

### Description

Capabilities of the foveated rendering implementation.

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.FoveatedRenderingCaps.None.md) | Foveated rendering is not supported. |
| [FoveationImage](Rendering.FoveatedRenderingCaps.FoveationImage.md) | The platform can use a foveation image to control the shading rate per tile in screen-space. |
| [NonUniformRaster](Rendering.FoveatedRenderingCaps.NonUniformRaster.md) | The platform can use non-uniform rasterization to redistribute the resolution density. |
| [ModeChangeOnlyBeforeRenderTargetSet](Rendering.FoveatedRenderingCaps.ModeChangeOnlyBeforeRenderTargetSet.md) | The platform requires that the mode change (enable/disable) to be done before changing render target. If this flag is not set the mode can be changed every drawcall. |
