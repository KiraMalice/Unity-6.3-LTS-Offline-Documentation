---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.GetPlatformTextureSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.GetPlatformTextureSettings.html"
source_sha256: 8bda3945753b7ad607ea776fc2ac7194e102e25ed6d8c0e35b79135cb3eebf72
---

# [TextureImporter](TextureImporter.md).GetPlatformTextureSettings

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public bool GetPlatformTextureSettings(string platform,
out int maxTextureSize,
out TextureImporterFormat textureFormat,
out int compressionQuality,
out bool etc1AlphaSplitEnabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | The platform for which settings are required (see options below). |
| maxTextureSize | Maximum texture width/height in pixels. |
| textureFormat | Format of the texture for the given platform. |
| compressionQuality | Value from 0..100, equivalent to the standard JPEG quality setting. |
| etc1AlphaSplitEnabled | Status of the ETC1 and alpha split flag. |

### Returns

**bool**
True if the platform override was found, false if no override was found.

### Description

Gets platform specific texture settings.

The values for the chosen platform are returned in the "out" parameters. The options for the platform string are "Standalone", "Web", "iPhone", "Android", "WebGL", "Windows Store Apps", "PS4", "XboxOne", "Nintendo Switch" and "tvOS".

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.UI;
using System.Collections;

public class DisplayInfo : EditorWindow
{
    [MenuItem("PlatformSettings/GetSettingsForAndroid")]
    static void GetAndroidSettings()
    {
        string  platformString = "Android";
        int     platformMaxTextureSize = 0;
        TextureImporterFormat platformTextureFmt;
        int     platformCompressionQuality = 0;
        bool    platformAllowsAlphaSplit = false;

        TextureImporter ti = (TextureImporter)TextureImporter.GetAtPath("Assets/characters.png");
        if (ti.GetPlatformTextureSettings(platformString, out platformMaxTextureSize, out platformTextureFmt, out platformCompressionQuality, out platformAllowsAlphaSplit))
        {
            Debug.Log("Found some overrides for platform: " + platformString);
        }
    }
}
```

---

## Declaration

```csharp
public bool GetPlatformTextureSettings(string platform,
out int maxTextureSize,
out TextureImporterFormat textureFormat,
out int compressionQuality);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | The platform whose settings are required (see below). |
| maxTextureSize | Maximum texture width/height in pixels. |
| textureFormat | Format of the texture. |
| compressionQuality | Value from 0..100, equivalent to the standard JPEG quality setting. |

### Returns

**bool**
True if the platform override was found, false if no override was found.

### Description

Gets platform specific texture settings.

The values for the chosen platform are returned in the "out" parameters. The options for the platform string are "Standalone", "Web", "iPhone", "Android", "WebGL", "Windows Store Apps", "PS4", "XboxOne", "Nintendo Switch" and "tvOS".

---

## Declaration

```csharp
public bool GetPlatformTextureSettings(string platform,
out int maxTextureSize,
out TextureImporterFormat textureFormat);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | The platform whose settings are required (see below). |
| maxTextureSize | Maximum texture width/height in pixels. |
| textureFormat | Format of the texture. |

### Returns

**bool**
True if the platform override was found, false if no override was found.

### Description

Gets platform specific texture settings.

The values for the chosen platform are returned in the "out" parameters. The options for the platform string are "Standalone", "Web", "iPhone", "Android", "WebGL", "Windows Store Apps", "PS4", "XboxOne", "Nintendo Switch" and "tvOS".

---

## Declaration

```csharp
public TextureImporterPlatformSettings GetPlatformTextureSettings(string platform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platform | The platform whose settings are required (see below). |

### Returns

**TextureImporterPlatformSettings**
A [TextureImporterPlatformSettings](TextureImporterPlatformSettings.md) structure containing the platform parameters.

### Description

Gets platform specific texture settings.

Returns the parameters for the chosen platform. The options for the platform string are "Standalone", "Web", "iPhone", "Android", "WebGL", "Windows Store Apps", "PS4", "XboxOne", "Nintendo Switch" and "tvOS".
