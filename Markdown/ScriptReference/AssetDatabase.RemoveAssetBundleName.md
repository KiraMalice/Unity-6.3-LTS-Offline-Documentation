---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.RemoveAssetBundleName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.RemoveAssetBundleName.html"
source_sha256: 1b788e4576f075780dc56a3de2c2856bfdd8c0c9881041f3f4a3d8bab36be791
---

# [AssetDatabase](AssetDatabase.md).RemoveAssetBundleName

## Declaration

```csharp
public static bool RemoveAssetBundleName(string assetBundleName,
bool forceRemove);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetBundleName | The AssetBundle name you want to remove. |
| forceRemove | Flag to indicate if you want to remove the AssetBundle name even it's in use. |

### Description

Remove the AssetBundle name from the Asset Database.

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Remove Bundle Name")]
    static void RemoveAssetBundleNameExample()
    {
        //Remove Asset Bundle name that is on Cube.prefab and it's dependencies
        var prefabPath = "Assets/Prefabs/Cube.prefab";
        var assetBundleName = AssetDatabase.GetImplicitAssetBundleName(prefabPath);
        var assetBundleDependencies = AssetDatabase.GetAssetBundleDependencies(assetBundleName, true);
        AssetDatabase.RemoveAssetBundleName(assetBundleName, true);
        foreach (var bundleName in assetBundleDependencies)
        {
            AssetDatabase.RemoveAssetBundleName(bundleName, true);
        }
    }
}
```
