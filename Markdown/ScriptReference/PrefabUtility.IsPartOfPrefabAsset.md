---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsPartOfPrefabAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsPartOfPrefabAsset.html"
source_sha256: dcb2fe4acd4afce38cbca4122905ad645207d4c98abf6774263a3f5d8d672a07
---

# [PrefabUtility](PrefabUtility.md).IsPartOfPrefabAsset

## Declaration

```csharp
public static bool IsPartOfPrefabAsset(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**bool**
True if the object is part of a Prefab Asset.

### Description

Returns true if the given object is part of a Prefab Asset.

Returns false if the object is part of a Prefab instance in a scene. To check if an object is part of a Prefab instance in a scene, use [PrefabUtility.IsPartOfNonAssetPrefabInstance](PrefabUtility.IsPartOfNonAssetPrefabInstance.md).  
  
It also returns false for prefab contents loaded in prefab editing mode, since these prefab contents are loaded into a preview scene and are not part of an asset while being edited in prefab editing mode. To check if an object is part of the prefab's contents in prefab editing mode, use [PrefabStage.IsPartOfPrefabContents](SceneManagement.PrefabStage.IsPartOfPrefabContents.md).
