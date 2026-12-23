---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetImplicitAssetBundleName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetImplicitAssetBundleName.html"
source_sha256: 4350b02c0139781dd1078db43d9ccedfd753737c67e43bfc8b60bcd13d645f5c
---

# [AssetDatabase](AssetDatabase.md).GetImplicitAssetBundleName

## Declaration

```csharp
public static string GetImplicitAssetBundleName(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | The asset's path. |

### Returns

**string**
Returns the name of the AssetBundle that a given asset belongs to. See the method description for more details.

### Description

Returns the name of the AssetBundle that a given asset belongs to.

If the asset has been explicitly assigned to an AssetBundle, then that value is returned.
If the asset doesn't belong to an AssetBundle, its parent folders are traversed until one that belongs to an AssetBundle is found. If a folder that matches this condition is found, its AssetBundle name is returned. If none is found, an empty string is returned.

```csharp
using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEditor;
public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Check Bundle Names")]
    static void CheckBundleNames()
    {
        var assetsWithIncorrectBundle = new List<string>();
        var correctBundleName = "metaltexturebundle";
        //Check if any of the assets have an incorrect bundle set to them
        for (var i = 0; i < 10; i++)
        {
            var texturePath = $"Assets/Textures/Metal/Metal{i}.png";
            if(AssetDatabase.GetImplicitAssetBundleName(texturePath) != correctBundleName)
                assetsWithIncorrectBundle.Add(texturePath);
        }

        //If no such assets exist then return
        if (!assetsWithIncorrectBundle.Any())
            return;
        //If there are such assets then print them out
        var incorrectAssetNames = "";
        foreach (var asset in assetsWithIncorrectBundle)
        {
            incorrectAssetNames += $"\"{asset}\" ";
        }
        Debug.LogWarning($"Assets with an incorrect Asset Bundle {incorrectAssetNames}");
    }
}
```
