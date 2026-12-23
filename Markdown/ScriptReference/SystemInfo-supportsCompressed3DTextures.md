---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsCompressed3DTextures.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsCompressed3DTextures.html"
source_sha256: 193c694190a861908bfaf476e4910ce9311e790b3d88b4ba82e3c709f70ecc79
---

# [SystemInfo](SystemInfo.md).supportsCompressed3DTextures

## Declaration

```csharp
public static bool supportsCompressed3DTextures;
```

### Description

Are compressed formats for 3D (volume) textures supported? (Read Only).

Not all graphics APIs and platforms support compressed [Texture3D](Texture3D.md) textures, for example Metal on macOS before 10.15 does not.  
  
Additional resources: [supports3DTextures](SystemInfo-supports3DTextures.md), [Texture3D.SetPixelData](Texture3D.SetPixelData.md), [Texture3D.GetPixelData](Texture3D.GetPixelData.md).
