---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSTextureTable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSTextureTable.html"
source_sha256: 3a0e45cfd7b2237f04529db90cce372551368c4f947c2ca587cb5aa88fd648a7
---

# DLSSTextureTable

struct in
UnityEngine.NVIDIA

/

Implemented in:[UnityEngine.NVIDIAModule](UnityEngine.NVIDIAModule.md)

## Declaration

```csharp

```

### Description

The set of texture slots available for the [DLSSContext](NVIDIA.DLSSContext.md). SA [GraphicsDevice.ExecuteDLSS](NVIDIA.GraphicsDevice.ExecuteDLSS.md)

### Properties

| Property | Description |
| --- | --- |
| [biasColorMask](NVIDIA.DLSSTextureTable-biasColorMask.md) | A mask, same size as colorInput, preferably of format R8\_UNORM that informs DLSS of possible moving pixels. If heavy ghosting is encountered, set pixels to this mask to fix the problem. This texture is optional. |
| [colorInput](NVIDIA.DLSSTextureTable-colorInput.md) | The input color buffer to upsample for DLSSContext. This texture is mandatory and you must set it to a non-null value. |
| [colorOutput](NVIDIA.DLSSTextureTable-colorOutput.md) | The output color buffer to write the upsampling result for DLSSContext. This must be large enough to fit in the output rect specified in the command. This texture is mandatory and you must set it to a non-null value. |
| [depth](NVIDIA.DLSSTextureTable-depth.md) | The input depth buffer. This must be the same size as the input color buffer. This texture is mandatory and you must set it to a non-null value. |
| [exposureTexture](NVIDIA.DLSSTextureTable-exposureTexture.md) | A 1x1 texture with pre-exposure values. If you do not use pre-exposure, do not set this texture. This texture is optional. |
| [motionVectors](NVIDIA.DLSSTextureTable-motionVectors.md) | The motion vectors requested by the DLSSContext. Depending on the DLSSFeatureFlags specified in DLSSContext.initData, this buffer can be a smaller scale or the full output resolution. This texture is mandatory and you must set it to a non-null value. |
| [transparencyMask](NVIDIA.DLSSTextureTable-transparencyMask.md) | A transparency bit mask. This must be the same size as the input texture. This texture helps the DLSSContext with ghosting issues. This texture is optional. |
