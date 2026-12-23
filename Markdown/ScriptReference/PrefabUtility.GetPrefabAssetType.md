---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetPrefabAssetType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetPrefabAssetType.html"
source_sha256: d6196fd8d724818cadcd944b04b2b7b0201f23f71f3ff973c593e76452185c56
---

# [PrefabUtility](PrefabUtility.md).GetPrefabAssetType

## Declaration

```csharp
public static PrefabAssetType GetPrefabAssetType(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | An object that is part of a Prefab Asset or Prefab instance. |

### Returns

**PrefabAssetType**
The type of Prefab.

### Description

Retrieves an enum value indicating the type of Prefab Asset, such as Regular Prefab, Model Prefab and Prefab Variant.
