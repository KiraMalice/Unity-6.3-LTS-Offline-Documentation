---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetAssetPathsFromAssetBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetAssetPathsFromAssetBundle.html"
source_sha256: 1c76d37ccaadfd5ba017a464a78ba2c6a694ec6321737180b5e04e3bd34ce4aa
---

# [AssetDatabase](AssetDatabase.md).GetAssetPathsFromAssetBundle

## Declaration

```csharp
public static string[] GetAssetPathsFromAssetBundle(string assetBundleName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetBundleName | The name of the AssetBundle. |

### Description

Returns an array containing the paths of all assets marked with the specified AssetBundle name.

All paths returned are relative to the project folder, for example: "Assets/MyTextures/hello.png" will be returned if "hello.png" has been added to an Asset Bundle.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;

public class GetAssetPathsFromAssetBundleExample : MonoBehaviour
{
    [MenuItem("APIExamples/GetAssetPathsFromAssetBundle")]
    static void GatherAllAssetsInAssetBundles()
    {
        string[] allAssetBundles = AssetDatabase.GetAllAssetBundleNames();

        List<string> allAssetsInAnAssetBundle = new List<string>();
        for (int i = 0; i < allAssetBundles.Length; ++i)
        {
            var curBundleName = allAssetBundles[i];
            var assetsInCurBundle = AssetDatabase.GetAssetPathsFromAssetBundle(curBundleName);

            allAssetsInAnAssetBundle.AddRange(assetsInCurBundle);
        }

        //allAssetsInAnAssetBundle now contains all assets that belong to an asset bundle
    }
}
```
