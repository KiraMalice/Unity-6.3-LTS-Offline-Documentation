---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.IsForeignAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.IsForeignAsset.html"
source_sha256: c384a6fd0f6a0d28c7416b3a38ab3596696900ba782795431d1297189d05b16f
---

# [AssetDatabase](AssetDatabase.md).IsForeignAsset

## Declaration

```csharp
public static bool IsForeignAsset(Object obj);
```

## Declaration

```csharp
public static bool IsForeignAsset(EntityId entityId);
```

## Declaration

```csharp
Obsolete 


public static bool IsForeignAsset(int instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object of the asset. |
| entityId | The EntityID of the asset. |
| instanceID | The InstanceID of the asset. |

### Returns

**bool**
Returns true if the asset is a foreign asset, and false otherwise.

### Description

Determines whether a given asset is an external asset, also known as a foreign asset.

A foreign asset is any asset that isn't created within Unity, for example a .png texture file. An asset created in Unity is a [Native asset importers reference](../Manual/assets-supported-types.md), for example a material or a prefab.  
  
Unity creates a serialized representation of foreign assets in the Project's Library folder during import. This happens when the asset is first added, when it's updated externally, or when you modify its import settings in the Editor.  
  
Additional resources: [AssetDatabase.IsNativeAsset](AssetDatabase.IsNativeAsset.md).

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Find Foreign Assets")]
    static void FindForeignAssets()
    {
        //Find all foreign assets
        foreach (var guid in AssetDatabase.FindAssets("",new []{"Assets"}))
        {
            var path = AssetDatabase.GUIDToAssetPath(guid);
            var asset = AssetDatabase.LoadMainAssetAtPath(path);
            var assetIsForeign = AssetDatabase.IsForeignAsset(asset);
            if(assetIsForeign)
                Debug.Log(asset);
        }
    }
}
```
