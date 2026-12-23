---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetAssetPathsFromAssetBundleAndAssetName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetAssetPathsFromAssetBundleAndAssetName.html"
source_sha256: dce9cedc0c17604ccfd9b6b351299ff96fad911739d5caff0e3cd59ece65f2a5
---

# [AssetDatabase](AssetDatabase.md).GetAssetPathsFromAssetBundleAndAssetName

## Declaration

```csharp
public static string[] GetAssetPathsFromAssetBundleAndAssetName(string assetBundleName,
string assetName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetBundleName | The name of the AssetBundle. |
| assetName | The name of the asset. |

### Description

Get the Asset paths for all Assets tagged with assetBundleName and
named assetName.

Get the Asset paths for all Assets tagged with assetBundleName and named
assetName, regardless of extension or path e.g. "Assets/House.prefab",
"Assets/Textures/House.png" and "Assets/Data/House.xml" when assetName
is "House".

```csharp
using UnityEditor;
using UnityEngine;

public class ExampleScript
{
    [MenuItem("AssetDatabase/Display assets in an AssetBundle")]
    static void ExampleScriptCode1()
    {
        string[] assetPaths = AssetDatabase.GetAssetPathsFromAssetBundleAndAssetName("assetname", "House");
        foreach (var assetPath in assetPaths)
            Debug.Log(assetPath);
    }

    [MenuItem("AssetDatabase/AssetBundle creation")]
    static void ExampleScriptCode2()
    {
        BuildPipeline.BuildAssetBundles("Assets/AssetBundles", BuildAssetBundleOptions.None, BuildTarget.StandaloneOSX);
    }
}
```
