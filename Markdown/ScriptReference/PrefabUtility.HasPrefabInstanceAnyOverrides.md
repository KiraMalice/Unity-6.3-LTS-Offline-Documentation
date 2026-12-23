---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.HasPrefabInstanceAnyOverrides.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.HasPrefabInstanceAnyOverrides.html"
source_sha256: 83aac0181643a1f03e7b27e8d8b813ce777a583fc0430f5ef2ab1d256fc16074
---

# [PrefabUtility](PrefabUtility.md).HasPrefabInstanceAnyOverrides

## Declaration

```csharp
public static bool HasPrefabInstanceAnyOverrides(GameObject instanceRoot,
bool includeDefaultOverrides);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceRoot | The root GameObject of the Prefab instance to check. |
| includeDefaultOverrides | Set to true to consider default overrides as overrides too. |

### Returns

**bool**
Returns true if there are any overrides.

### Description

Returns true if the given Prefab instance has any overrides.

This method is the quickest way to check if a Prefab instance has any overrides, when not needing to know what those overrides are.  
  
The includeDefaultOverrides parameter should normally be set to false, except for debugging purposes. If set to true, the method will normally return true for all Prefabs instances, since all Prefab instances have default overrides for the root position and rotation, among others.
