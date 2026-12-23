---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.GetAutomaticFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.GetAutomaticFormat.html"
source_sha256: 38c5779f454760cfc90dcbaebf4b9d036027329da59fde04ec0bf53fba4adfe3
---

# [TextureImporter](TextureImporter.md).GetAutomaticFormat

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public TextureImporterFormat GetAutomaticFormat(string platform);
```

### Returns

**TextureImporterFormat**
Format chosen by the system for the provided platform, TextureImporterFormat.Automatic if the platform does not exist.

### Description

Returns the TextureImporterFormat that would be automatically chosen for this platform.

The options for the platform string are "Standalone", "Web", "iPhone", "Android", "WebGL", "Windows Store Apps", "PS4", "PSM", "XboxOne", "Nintendo Switch" and "tvOS".
