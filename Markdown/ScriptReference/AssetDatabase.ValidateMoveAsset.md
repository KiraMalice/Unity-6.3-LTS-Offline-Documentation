---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ValidateMoveAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ValidateMoveAsset.html"
source_sha256: 2a58f513f9e11f5f4ae575089c7838948913f7e18e06e2fb3cdf8916a6d449a0
---

# [AssetDatabase](AssetDatabase.md).ValidateMoveAsset

## Declaration

```csharp
public static string ValidateMoveAsset(string oldPath,
string newPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| oldPath | The path where the asset currently resides. |
| newPath | The path which the asset should be moved to. |

### Returns

**string**
An empty string if the asset can be moved, otherwise an error message.

### Description

Checks if an asset file can be moved from one folder to another. (Without actually moving the file).

All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".  
  
Additional resources: [AssetDatabase.MoveAsset](AssetDatabase.MoveAsset.md).

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Move With Validate")]
    public static void MoveWithValidate()
    {
        for (var i = 0; i < 5; i++)
        {
            var oldPath = $"Assets/Textures/Building/BuildingTexture{i}.png";
            var newPath = $"Assets/Textures/Construction/BuildingTexture{i}.png";
            var moveResult = AssetDatabase.ValidateMoveAsset(oldPath, newPath);

            if (moveResult == "")
                AssetDatabase.MoveAsset(oldPath, newPath);
            else
                Debug.LogError($"Couldn't move {oldPath} because {moveResult}");
        }
    }
}
```
