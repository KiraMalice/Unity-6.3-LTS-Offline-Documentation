---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.IsDefaultPlatformTextureFormatValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.IsDefaultPlatformTextureFormatValid.html"
source_sha256: e5a782da19538539bf1d1c34db98371cdc3d1e8c6a227c9fc73875dbeee7fac5
---

# [TextureImporter](TextureImporter.md).IsDefaultPlatformTextureFormatValid

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public static bool IsDefaultPlatformTextureFormatValid(TextureImporterType textureType,
TextureImporterFormat currentFormat);
```

### Parameters

| Parameter | Description |
| --- | --- |
| currentFormat | The TextureImporterType that the importer uses. |
| textureType | The TextureImporterFormat to validate. |

### Returns

**bool**
Returns true if [TextureImporterFormat](TextureImporterFormat.md) is valid and can be set. Returns false otherwise.

### Description

Validates [TextureImporterFormat](TextureImporterFormat.md) based on the type of the current format ([TextureImporterType](TextureImporterType.md)) and the default platform.

This method depends on the platforms that are available in the current Unity installation. Because some platforms do not support all formats, these formats cannot be used with the Default Settings. Use this method to check that a format is valid and can be set.
