---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.MoveAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.MoveAsset.html"
source_sha256: 84f5cd2a47463e4137992be50302f6cc4b5c9f64339d7791ed9367257f890cc5
---

# [AssetDatabase](AssetDatabase.md).MoveAsset

## Declaration

```csharp
public static string MoveAsset(string oldPath,
string newPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| oldPath | The path where the asset currently resides. |
| newPath | The path which the asset should be moved to. |

### Returns

**string**
An empty string if the asset has been successfully moved, otherwise an error message.

### Description

Move an asset file (or folder) from one folder to another.

All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Move All Scenes To 'Scenes' Folder")]
    static void MoveScenes()
    {
        foreach (var asset in AssetDatabase.FindAssets("t: Scene"))
        {
            var path = AssetDatabase.GUIDToAssetPath(asset);
            var assetName = AssetDatabase.LoadMainAssetAtPath(path).name;
            AssetDatabase.MoveAsset(path, $"Assets/Scenes/{assetName}.unity");
        }
    }
}
```
