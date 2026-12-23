---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ExtractAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ExtractAsset.html"
source_sha256: 05a3c74ee2de7ae2c192f64f219ae86b9e7465238baabd7fdc0f4c41bd305e86
---

# [AssetDatabase](AssetDatabase.md).ExtractAsset

## Declaration

```csharp
public static string ExtractAsset(Object asset,
string newPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| asset | The sub-asset to extract. |
| newPath | The file path of the new Asset. |

### Returns

**string**
An empty string if Unity has successfully extracted the Asset, or an error message if not.

### Description

Creates an external Asset from an object (such as a Material) by extracting it from within an imported asset (such as an FBX file).

**NOTE:** The feature is currently only available for materials embedded in model assets.  
  
All file paths are relative to the project folder. For example: "Assets/Materials/myMaterial.mat".  
  
Method throws **ArgumentNullException** when the Asset is *null* and **ArgumentException** when the file path is *null or empty*.

```csharp
using UnityEngine;
using UnityEditor;

public class Extractor
{
    public static void ExtractFromAsset(Object subAsset, string destinationPath)
    {
        string assetPath = AssetDatabase.GetAssetPath(subAsset);

        AssetDatabase.ExtractAsset(subAsset, destinationPath);

        AssetDatabase.WriteImportSettingsIfDirty(assetPath);
        AssetDatabase.ImportAsset(assetPath, ImportAssetOptions.ForceUpdate);
    }
}
```
