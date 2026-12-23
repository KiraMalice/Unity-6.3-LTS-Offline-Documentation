---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetMainAssetTypeFromGUID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetMainAssetTypeFromGUID.html"
source_sha256: 2ead4f0a78cac5d703a97cd66633ccd30c10cd61d4b9336b1a704c319db80ef0
---

# [AssetDatabase](AssetDatabase.md).GetMainAssetTypeFromGUID

## Declaration

```csharp
public static Type GetMainAssetTypeFromGUID(GUID guid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The GUID of the asset. |

### Returns

**Type**
Returns the type of the main asset object with `guid`.

### Description

Obtains the type of the main object of a given asset.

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
            var typeString = AssetDatabase.GetMainAssetTypeFromGUID(new GUID(guid)).ToString();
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
