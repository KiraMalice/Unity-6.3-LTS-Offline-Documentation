---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsPrefabAssetMissing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsPrefabAssetMissing.html"
source_sha256: 6bbc83f01d2c5fa793e2fb36c944d8ad8d3bc77c861b95b1d84b72fe6ca10076
---

# [PrefabUtility](PrefabUtility.md).IsPrefabAssetMissing

## Declaration

```csharp
public static bool IsPrefabAssetMissing(Object instanceComponentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceComponentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**bool**
True if the given object is part of a Prefab instance but the source asset is missing.

### Description

Returns true if the given object is part of a Prefab instance but the source asset is missing.
