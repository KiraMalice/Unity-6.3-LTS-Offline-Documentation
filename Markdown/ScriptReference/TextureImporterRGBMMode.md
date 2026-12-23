---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterRGBMMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterRGBMMode.html"
source_sha256: 5e78a432dca90890cdc908ac08e73490c2f1c9f40e23308939e56cf577901e58
---

# TextureImporterRGBMMode

enumeration

## Declaration

```csharp

```

### Description

RGBM encoding mode for HDR textures in [TextureImporter](TextureImporter.md).

HDR texture data (i.e. coming from .exr or .hdr files) can be encoded into RGBM format by Unity. This setting controls how the encoding is done. Default is "Auto", which means do RGBM encoding when source data is HDR.  
  
RGBM encoding packs [0;8] range into [0;1] with multiplier stored in the alpha channel. Final value is RGB\*A\*8.  
  
Additional resources: TextureImporterSettings.rgbm.

### Properties

| Property | Description |
| --- | --- |
| [Auto](TextureImporterRGBMMode.Auto.md) | Do RGBM encoding when source data is HDR in TextureImporter. |
| [On](TextureImporterRGBMMode.On.md) | Do RGBM encoding in TextureImporter. |
| [Off](TextureImporterRGBMMode.Off.md) | Do not perform RGBM encoding in TextureImporter. |
| [Encoded](TextureImporterRGBMMode.Encoded.md) | Source texture is already RGBM encoded in TextureImporter. |
