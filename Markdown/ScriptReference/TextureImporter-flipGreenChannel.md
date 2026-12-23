---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-flipGreenChannel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-flipGreenChannel.html"
source_sha256: a07318b794639f000b6e7aacdd9300d4bd2226fe341fdbe8aef004f9dc1fdf5f
---

# [TextureImporter](TextureImporter.md).flipGreenChannel

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public bool flipGreenChannel;
```

### Description

Indicates whether to invert the green channel values of a normal map.

Inverting the green (Y) channel values of a normal map is useful if the normal map uses a different convention to what Unity expects.  
  
If the normal map conventions require more general channel swizzles or inversions, use the [swizzleR](TextureImporter-swizzleR.md), [swizzleG](TextureImporter-swizzleG.md), [swizzleB](TextureImporter-swizzleB.md), [swizzleA](TextureImporter-swizzleA.md) settings.
