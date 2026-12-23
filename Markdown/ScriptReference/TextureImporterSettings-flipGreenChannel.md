---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-flipGreenChannel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-flipGreenChannel.html"
source_sha256: 771aeb42fb3400b3e55d4af0a00da235f0e8bfda4f5e8acb224feab4a59460b9
---

# [TextureImporterSettings](TextureImporterSettings.md).flipGreenChannel

## Declaration

```csharp
public bool flipGreenChannel;
```

### Description

Indicates whether to invert the green channel values of a normal map.

Inverting the green (Y) channel values of a normal map is useful if the normal map uses a different convention to what Unity expects.  
  
If the normal map conventions require more general channel swizzles or inversions, use the [swizzleR](TextureImporterSettings-swizzleR.md), [swizzleG](TextureImporterSettings-swizzleG.md), [swizzleB](TextureImporterSettings-swizzleB.md), [swizzleA](TextureImporterSettings-swizzleA.md) settings.
