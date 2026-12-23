---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetMainAssetTypeAtPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetMainAssetTypeAtPath.html"
source_sha256: 4aaa0ba7b24fc93b198ca3dd2392603e739d8877a397d24ea934bb5ac86a59ec
---

# [AssetDatabase](AssetDatabase.md).GetMainAssetTypeAtPath

## Declaration

```csharp
public static Type GetMainAssetTypeAtPath(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | Filesystem path of the asset to load. |

### Returns

**Type**
Returns the type of the main asset object at `assetPath`.

### Description

Obtains the type of the main asset object.

All paths are relative to the Project folder, for example: "Assets/MyTextures/hello.png".

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Print Type Count")]
    static void GetAllAssetTypeCount()
    {
        var typeCount = new Dictionary<string, uint>();
        //Put all the types that were found in the typeCount dictionary and increment their count
        foreach (var guid in AssetDatabase.FindAssets("", new []{"Assets"}))
        {
            var path = AssetDatabase.GUIDToAssetPath(guid);
            var typeString = AssetDatabase.GetMainAssetTypeAtPath(path).ToString();
            if (typeCount.ContainsKey(typeString))
                typeCount[typeString]++;
            else
                typeCount.Add(typeString, 1);
        }
        //Print types and their count into the Unity Console
        foreach (var element in typeCount)
        {
            Debug.Log(element);
        }
    }
}
```
