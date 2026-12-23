---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.SetPlatformTextureSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.SetPlatformTextureSettings.html"
source_sha256: 23c4eb7545e8ddea0c1e5573f40ecb72f93de838b934b0ef047fb4a88bfc99ff
---

# [TextureImporter](TextureImporter.md).SetPlatformTextureSettings

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public void SetPlatformTextureSettings(TextureImporterPlatformSettings platformSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platformSettings | A [TextureImporterPlatformSettings](TextureImporterPlatformSettings.md) instance that contains the platform settings. |

### Description

Sets specific target platform settings.

Setup the parameters for a specific platform as described in [TextureImporterPlatformSettings](TextureImporterPlatformSettings.md).

---

## Declaration

```csharp
Obsolete 


public void SetPlatformTextureSettings(string platform,
int maxTextureSize,
TextureImporterFormat textureFormat);
```

## Declaration

```csharp
Obsolete 


public void SetPlatformTextureSettings(string platform,
int maxTextureSize,
TextureImporterFormat textureFormat,
bool allowsAlphaSplit = False);
```

## Declaration

```csharp
Obsolete 


public void SetPlatformTextureSettings(string platform,
int maxTextureSize,
TextureImporterFormat textureFormat,
int compressionQuality,
bool allowsAlphaSplit);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | The platforms whose settings are to be changed (see below). |
| maxTextureSize | Maximum texture width/height in pixels. |
| textureFormat | Data format for the texture. |
| allowsAlphaSplit | Allows splitting of imported texture into RGB+A so that ETC1 compression can be applied (Android only, and works only on textures that are a part of some atlas). |
| compressionQuality | Value from 0..100, with 0, 50 and 100 being respectively Fast, Normal, Best quality options in the texture importer UI. For Crunch texture formats, this roughly corresponds to JPEG quality levels. |

### Description

Sets specific target platform settings.

The options for the platform string are: "Standalone", "iPhone", "Android", "WebGL", "Windows Store Apps", "PS4", "XboxOne", "Nintendo Switch" and "tvOS".
