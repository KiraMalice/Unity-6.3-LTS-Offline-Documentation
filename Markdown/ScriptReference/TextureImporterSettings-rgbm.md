---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-rgbm.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-rgbm.html"
source_sha256: 596787fe7416ea4805193691d686cf3cc890b67962c72838a572b9a5e58f64a0
---

**Method group is Obsolete**

# [TextureImporterSettings](TextureImporterSettings.md).rgbm

## Declaration

```csharp
Obsolete 

public TextureImporterRGBMMode rgbm;
```

### Description

RGBM encoding mode for HDR textures in [TextureImporter](TextureImporter.md).

HDR texture data (i.e. coming from .exr or .hdr files) can be encoded into RGBM format by Unity. This setting controls how the encoding is done. Default is "Auto", which means do RGBM encoding when source data is HDR.  
  
RGBM encoding packs [0;8] range into [0;1] with multiplier stored in the alpha channel. Final value is RGB\*A\*8.  
  
Additional resources: [TextureImporterRGBMMode](TextureImporterRGBMMode.md).
