---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsPartOfPrefabInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsPartOfPrefabInstance.html"
source_sha256: 82e13c2e7c8b4f41f71072a4352fc7081fc3c84dd6724a40b3385d31f4e15434
---

# [PrefabUtility](PrefabUtility.md).IsPartOfPrefabInstance

## Declaration

```csharp
public static bool IsPartOfPrefabInstance(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**bool**
True if the object is part of a Prefab instance.

### Description

Returns true if the given object is part of a Prefab instance.

It also returns true if the given object is part of Prefab instance that is inside a Prefab Asset. In that case both [IsPartOfPrefabAsset](PrefabUtility.IsPartOfPrefabAsset.md) and [IsPartOfPrefabInstance](PrefabUtility.IsPartOfPrefabInstance.md) will return true.  
  
If the given object is part of a Prefab instance where the asset is missing, it will still return true.  
  
To know if a given object is part of a Prefab instance but not part of a Prefab Asset, use [IsPartOfNonAssetPrefabInstance](PrefabUtility.IsPartOfNonAssetPrefabInstance.md).
