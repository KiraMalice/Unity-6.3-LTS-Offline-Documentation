---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.SavePrefabAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.SavePrefabAsset.html"
source_sha256: ed9206da7d989441d75aa896dafbf86c5a1bb7085edf75174e9acc36e598a8a4
---

# [PrefabUtility](PrefabUtility.md).SavePrefabAsset

## Declaration

```csharp
public static GameObject SavePrefabAsset(GameObject asset);
```

## Declaration

```csharp
public static GameObject SavePrefabAsset(GameObject asset,
out bool savedSuccessfully);
```

### Parameters

| Parameter | Description |
| --- | --- |
| asset | Any GameObject that is part of the Prefab Asset to save. |
| savedSuccessfully | The result of the save action, either successful or unsuccessful. Use this together with the console log to get more insight into the save process. |

### Returns

**GameObject**
The root GameObject of the saved Prefab Asset.

### Description

Saves the version of an existing Prefab Asset that exists in memory back to disk.

The GameObject must be part of an existing prefab asset. If you pass a GameObject from an instance of a prefab asset in a scene, Unity automatically finds and saves the corresponding prefab asset instead.  
  
Additional resources: [PrefabUtility.SaveAsPrefabAsset](PrefabUtility.SaveAsPrefabAsset.md), [PrefabUtility.GetCorrespondingObjectFromSource](PrefabUtility.GetCorrespondingObjectFromSource.md).
