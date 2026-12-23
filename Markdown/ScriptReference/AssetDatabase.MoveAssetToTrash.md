---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.MoveAssetToTrash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.MoveAssetToTrash.html"
source_sha256: f379d3ef553a8eae0cc5f503836a88ba1f7f077e1ec63641213e6b82b358be06
---

# [AssetDatabase](AssetDatabase.md).MoveAssetToTrash

## Declaration

```csharp
public static bool MoveAssetToTrash(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path of the asset or folder to be deleted. |

### Returns

**bool**
Returns true if the asset has been successfully removed, false if it doesn't exist or couldn't be removed.

### Description

Moves the specified asset or folder to the OS trash.

Paths should be relative to the project folder, for example: "Assets/MyTextures/hello.png"  
  
Additional resources: [AssetDatabase.DeleteAsset](AssetDatabase.DeleteAsset.md), [AssetDatabase.DeleteAssets](AssetDatabase.DeleteAssets.md), [AssetDatabase.MoveAssetsToTrash](AssetDatabase.MoveAssetsToTrash.md).

```csharp
using UnityEngine;
using UnityEditor;

//Note: When moving many Assets to trash and using version control integration it's better to use MoveAssetsToTrash method for performance reasons
public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Move All Files In Folder To Trash")]
    static void MoveAllFilesInFolderToTrash()
    {
        string[] unusedFolder = { "Assets/Unused" };
        foreach (var asset in AssetDatabase.FindAssets("", unusedFolder))
        {
            var path = AssetDatabase.GUIDToAssetPath(asset);
            AssetDatabase.MoveAssetToTrash(path);
        }
    }
}
```
