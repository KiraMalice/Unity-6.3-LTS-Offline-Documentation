---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsPartOfNonAssetPrefabInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsPartOfNonAssetPrefabInstance.html"
source_sha256: 9074fdecb80b0a45bb8429858578d72852ed7f2231dd94f7fe043ded74d03783
---

# [PrefabUtility](PrefabUtility.md).IsPartOfNonAssetPrefabInstance

## Declaration

```csharp
public static bool IsPartOfNonAssetPrefabInstance(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**bool**
True if the object is part of a Prefab instance that is not inside a Prefab Asset.

### Description

Returns true if the given object is part of a Prefab instance that is not part of a Prefab Asset.

Returns true if the object is part of a Prefab instance in a scene.   
  
If the given object is part of a Prefab instance where the asset is missing, it will still return true.
