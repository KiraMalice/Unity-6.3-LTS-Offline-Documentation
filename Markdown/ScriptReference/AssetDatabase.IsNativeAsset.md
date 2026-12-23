---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.IsNativeAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.IsNativeAsset.html"
source_sha256: 9df51a47ce39f06d2b8c1bdc8290f37403e8c0297c2f33a982c6c72c723ae72b
---

# [AssetDatabase](AssetDatabase.md).IsNativeAsset

## Declaration

```csharp
public static bool IsNativeAsset(Object obj);
```

## Declaration

```csharp
public static bool IsNativeAsset(EntityId entityId);
```

## Declaration

```csharp
Obsolete 


public static bool IsNativeAsset(int instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object of the asset. |
| entityId | The EntityID of the asset. |
| instanceID | The InstanceID of the asset. |

### Returns

**bool**
True if the asset is a native asset, otherwise false.

### Description

Determines whether the asset is a native asset.

A native asset is a file produced directly by Unity's serialization system (for example, a .mat material file is a native asset)  
  
Scenes, prefabs and assembly definitions aren't native assets. For more information, refer to [Native asset importers reference](../Manual/assets-supported-types.md).  
  
Additional resources: [AssetDatabase.IsForeignAsset](AssetDatabase.IsForeignAsset.md).

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/List All Native Files")]
    static void ListNativeFiles()
    {
        //List all native assets in the project
        foreach (var guid in AssetDatabase.FindAssets("", new []{"Assets"}))
        {
            var path = AssetDatabase.GUIDToAssetPath(guid);
            var asset = AssetDatabase.LoadMainAssetAtPath(path);
            if(AssetDatabase.IsNativeAsset(asset))
                Debug.Log(asset);
        }
    }
}
```
