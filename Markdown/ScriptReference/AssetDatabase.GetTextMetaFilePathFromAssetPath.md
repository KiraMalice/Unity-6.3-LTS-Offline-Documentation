---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetTextMetaFilePathFromAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetTextMetaFilePathFromAssetPath.html"
source_sha256: 8458d352ebb207965c7baa24a0de4059c5e65ebd8d180df1176db8f9decb2d4f
---

# [AssetDatabase](AssetDatabase.md).GetTextMetaFilePathFromAssetPath

## Declaration

```csharp
public static string GetTextMetaFilePathFromAssetPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path to the asset. |

### Returns

**string**
The path to the .meta text file or an empty string if the file does not exist.

### Description

Gets the path to the text .meta file associated with an asset.

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples
{
    [MenuItem("AssetDatabase/Get Meta file path of Animations")]
    static void GetMetaFilePathOfAllAnimations()

    {
        //This will create a list of file paths of all Animation assets.
        string[] animAssetsGuids = AssetDatabase.FindAssets("t:Animation");

        foreach (var animAssetGuid in animAssetsGuids)
        {
            //This will output the path of an asset and a .meta file associated with an asset
            string animAsset = AssetDatabase.GUIDToAssetPath(animAssetGuid);
            string metaPath = AssetDatabase.GetTextMetaFilePathFromAssetPath(animAsset);
            Debug.Log("Asset file path: " + animAsset);
            Debug.Log("Meta file path: " + metaPath);
        }
    }
}
```
