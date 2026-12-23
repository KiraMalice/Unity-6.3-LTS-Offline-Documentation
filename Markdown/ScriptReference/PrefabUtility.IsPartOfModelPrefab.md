---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsPartOfModelPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsPartOfModelPrefab.html"
source_sha256: 738b1a7553b9a5fb6fb1381f46034fb0becb987ac0ffd9613646c74597b4abf3
---

# [PrefabUtility](PrefabUtility.md).IsPartOfModelPrefab

## Declaration

```csharp
public static bool IsPartOfModelPrefab(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**bool**
True if the object is part of a Model Prefab.

### Description

Returns true if the given object is part of a Model Prefab Asset or Model Prefab instance.

An object is part of a Model Prefab instance if it has a Model Prefab as outermost Prefab instance root. To get the outermost Prefab instance root, use [GetOutermostPrefabInstanceRoot](PrefabUtility.GetOutermostPrefabInstanceRoot.md).
