---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.WriteImportSettingsIfDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.WriteImportSettingsIfDirty.html"
source_sha256: 5880e5b42b764662120bef4aa498ee603e1def007aa8a5efae58d3f61b2946ba
---

# [AssetDatabase](AssetDatabase.md).WriteImportSettingsIfDirty

## Declaration

```csharp
public static bool WriteImportSettingsIfDirty(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path to write the import settings to. |

### Returns

**bool**
Returns true if the operation was successful.

### Description

Writes the import settings to disk.

This method writes unsaved settings to disk, which results in the reimport of any assets that depend on these settings.

```csharp
using UnityEngine;
using UnityEditor;
public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Set Cookies Import Settings")]
    static void SetCookiesImportSettings()
    {
        for (var i = 0; i < 10; i++)
        {
            var texturePath = $"Assets/Lighting/Cookies/LightingCookie{i}.jpg";
            var textureImporter =
                TextureImporter.GetAtPath(texturePath) as TextureImporter;
            textureImporter.textureType = TextureImporterType.Cookie;
            textureImporter.alphaSource = TextureImporterAlphaSource.FromGrayScale;
            //This method saves the Cookies import settings, without it the editor will ask you to apply unapplied settings
            AssetDatabase.WriteImportSettingsIfDirty(texturePath);
        }
    }
}
```
