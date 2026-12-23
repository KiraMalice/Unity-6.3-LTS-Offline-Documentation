---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.GetAllowsAlphaSplitting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.GetAllowsAlphaSplitting.html"
source_sha256: 384c31c6a6c3d6c8fec860a88891fabfd9fd0139532a16ae57200569066ef99f
---

**Method group is Obsolete**

# [TextureImporter](TextureImporter.md).GetAllowsAlphaSplitting

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
Obsolete 


public bool GetAllowsAlphaSplitting();
```

### Returns

**bool**
True if the importer allows alpha split on the imported texture, False otherwise.

### Description

Getter for the flag that allows Alpha splitting on the imported texture when needed (for example ETC1 compression for textures with transparency).

This function has been deprecated, use [TextureImporter.GetPlatformTextureSettings](TextureImporter.GetPlatformTextureSettings.md).
