---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetAllAssetBundleNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetAllAssetBundleNames.html"
source_sha256: c434f87742d5260c34479ee5bb3ef617bba7afbab7b14949fb79481e4cf7b6b4
---

# [AssetDatabase](AssetDatabase.md).GetAllAssetBundleNames

## Declaration

```csharp
public static string[] GetAllAssetBundleNames();
```

### Returns

**string[]**
Returns an array of AssetBundle names.

### Description

Obtain all the AssetBundle names registered in the Asset Database.

```csharp
using UnityEditor;
using UnityEngine;

public class GetAssetBundleNames
{
    [MenuItem("Assets/Get Asset Bundle names")]
    static void GetNames()
    {
        var names = AssetDatabase.GetAllAssetBundleNames();
        foreach (string name in names)
            Debug.Log("Asset Bundle: " + name);
    }
}
```
