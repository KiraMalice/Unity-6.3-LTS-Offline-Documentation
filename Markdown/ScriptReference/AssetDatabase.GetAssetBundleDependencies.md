---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetAssetBundleDependencies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetAssetBundleDependencies.html"
source_sha256: f3da0604276b77c591bb81107ef385aeea5b86e4534d82715a8ee2ba933d8d49
---

# [AssetDatabase](AssetDatabase.md).GetAssetBundleDependencies

## Declaration

```csharp
public static string[] GetAssetBundleDependencies(string assetBundleName,
bool recursive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetBundleName | The name of the AssetBundle for which dependencies are required. |
| recursive | If false, returns only AssetBundles which are direct dependencies of the input; if true, includes all indirect dependencies of the input. |

### Returns

**string[]**
The names of all AssetBundles that the input depends on.

### Description

Given an **assetBundleName**, returns the list of AssetBundles that it depends on.

```csharp
using System.Text;
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Find Bundles With Dependencies")]
    static void BundleDependency()
    {
        var allBundleNames = AssetDatabase.GetAllAssetBundleNames();
        foreach (var bundle in allBundleNames)
        {
            var dependencies = AssetDatabase.GetAssetBundleDependencies(bundle, true);
            if (dependencies.Length == 0)
                continue;
            var dependencyString = new StringBuilder();
            foreach (var dependency in dependencies)
            {
                dependencyString.Append($"\"{dependency}\" ");
            }
            Debug.Log($"{bundle} depends on {dependencyString}");
        }
    }
}
```
