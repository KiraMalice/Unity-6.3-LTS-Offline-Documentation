---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.DeleteAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.DeleteAsset.html"
source_sha256: ce428a509397598bac88df36ae26ed4366da219e3a94d84d83c041603f640483
---

# [AssetDatabase](AssetDatabase.md).DeleteAsset

## Declaration

```csharp
public static bool DeleteAsset(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path of the asset or folder to be deleted. |

### Returns

**bool**
Returns true if the asset has been successfully removed, false if it doesn't exist or couldn't be removed.

### Description

Deletes the specified asset or folder.

Paths should be relative to the project folder, for example: "Assets/MyTextures/hello.png"  
  
Additional resources: [AssetDatabase.DeleteAssets](AssetDatabase.DeleteAssets.md), [AssetDatabase.MoveAssetToTrash](AssetDatabase.MoveAssetToTrash.md), [AssetDatabase.MoveAssetsToTrash](AssetDatabase.MoveAssetsToTrash.md).

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Delete Files In 'Unused' Folder")]
    static void DeleteAllFilesInFolder()
    {
        //"Assets/Unused" folder should exist before running this Method
        string[] unusedFolder = { "Assets/Unused" };
        foreach (var asset in AssetDatabase.FindAssets("", unusedFolder))
        {
            var path = AssetDatabase.GUIDToAssetPath(asset);
            AssetDatabase.DeleteAsset(path);
        }
    }
}
```
