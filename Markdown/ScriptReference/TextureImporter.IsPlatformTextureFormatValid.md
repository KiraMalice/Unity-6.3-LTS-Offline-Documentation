---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.IsPlatformTextureFormatValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.IsPlatformTextureFormatValid.html"
source_sha256: b2ce468b4583d450b40720273cc4c949172dff000729e38888cc3a3ccad75310
---

# [TextureImporter](TextureImporter.md).IsPlatformTextureFormatValid

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public static bool IsPlatformTextureFormatValid(TextureImporterType textureType,
BuildTarget target,
TextureImporterFormat currentFormat);
```

### Parameters

| Parameter | Description |
| --- | --- |
| textureType | The TextureImporterType that the importer uses. |
| target | The platform that the setting targets, referred to as the BuilTarget. |
| currentFormat | The TextureImporterFormat to validate. |

### Returns

**bool**
Returns true if [TextureImporterFormat](TextureImporterFormat.md) is valid and can be set. Returns false otherwise.

### Description

Validates [TextureImporterFormat](TextureImporterFormat.md) based on a specified import type ([TextureImporterType](TextureImporterType.md)) and a specified build target ([BuildTarget](BuildTarget.md).).

[TextureImporterFormat](TextureImporterFormat.md) is not available for all platforms based on the [TextureImporterType](TextureImporterType.md) of a given Texture. Use this method to check that the format set with SetPlatformTextureSettings is a valid format.
