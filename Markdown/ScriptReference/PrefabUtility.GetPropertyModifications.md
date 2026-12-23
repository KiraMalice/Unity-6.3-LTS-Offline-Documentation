---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetPropertyModifications.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetPropertyModifications.html"
source_sha256: 729492ab22ee4b6414c5e9b0c79961a66b9838d515123c26e9c39d4ac8e7b764
---

# [PrefabUtility](PrefabUtility.md).GetPropertyModifications

## Declaration

```csharp
public static PropertyModification[] GetPropertyModifications(Object targetPrefab);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetPrefab | Can be a Prefab instance in the scene or a Prefab instance in an Prefab Asset (e.g a Variant asset). |

### Description

Returns all modifications that have been applied to a particular prefab instance in a scene or modifications for a prefab instance in an asset.

This method returns an array of [PropertyModification](PropertyModification.md) objects that represent all modifications that have been applied to the given Prefab instance.  
  
For details about the fields of the returned [PropertyModification](PropertyModification.md) objects, refer to [SetPropertyModifications](PrefabUtility.SetPropertyModifications.md) .  
  
Alternatively, use [GetObjectOverrides](PrefabUtility.GetObjectOverrides.md), which has Apply and Revert functionality to get property overrides information for a prefab instance.  
  
GetPropertyModifications has the following limitations:

- It returns both default and non-default overrides.
- It returns overrides for all child GameObjects and their components.
- It returns overrides that are no longer valid.
- It can return null.

Additional resources:
[GetObjectOverrides](PrefabUtility.GetObjectOverrides.md)
[GetAddedComponents](PrefabUtility.GetAddedComponents.md) [GetRemovedComponents](PrefabUtility.GetRemovedComponents.md) [GetAddedGameObjects](PrefabUtility.GetAddedGameObjects.md)
[GetRemovedGameObjects](PrefabUtility.GetRemovedGameObjects.md).
