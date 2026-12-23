---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-compressionQuality.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-compressionQuality.html"
source_sha256: 1c1244c6242f88703108d69273bb7fb7df4353acec33ed64365d751c42851038
---

# [TextureImporter](TextureImporter.md).compressionQuality

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public int compressionQuality;
```

### Description

The quality of the texture after Crunch compresses it. The range is 0 through 100. A higher value means a larger, better-quality texture, but a longer compression time because Crunch needs more time to try different texture encodings.

This will only affect the default platform setting. Additional resources: [TextureImporterPlatformSettings](TextureImporterPlatformSettings.md), [TextureCompressionQuality](TextureCompressionQuality.md), [TextureImporter.SetPlatformTextureSettings](TextureImporter.SetPlatformTextureSettings.md).
