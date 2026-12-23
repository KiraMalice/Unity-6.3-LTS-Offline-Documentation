---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CameraHDRMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CameraHDRMode.html"
source_sha256: cf1d1bfcf56a20a86743ab0a400f7fd35cf4b08e63da7a1442537739769b6024
---

# CameraHDRMode

enumeration

## Declaration

```csharp

```

### Description

The HDR mode to use for rendering.

When HDR is enabled for the current [GraphicsTier](Rendering.GraphicsTier.md) this selects the format to use for the HDR buffer. You can only set a Graphics Tier in the Built-in Render Pipeline.  
  
Additional resources: [TierSettings.hdr](Rendering.TierSettings-hdr.md), [Camera.allowHDR](Camera-allowHDR.md).

### Properties

| Property | Description |
| --- | --- |
| [FP16](Rendering.CameraHDRMode.FP16.md) | Uses RenderTextureFormat.ARGBHalf. |
| [R11G11B10](Rendering.CameraHDRMode.R11G11B10.md) | Uses RenderTextureFormat.RGB111110Float. |
