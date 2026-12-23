---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetPrefabAssetPathOfNearestInstanceRoot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetPrefabAssetPathOfNearestInstanceRoot.html"
source_sha256: b881cdc98cced192d20782c6847cf1f83407d905d597c0926db41b783086611a
---

# [PrefabUtility](PrefabUtility.md).GetPrefabAssetPathOfNearestInstanceRoot

## Declaration

```csharp
public static string GetPrefabAssetPathOfNearestInstanceRoot(Object instanceComponentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceComponentOrGameObject | An object in the Prefab instance to get the asset path of. |

### Returns

**string**
The asset path.

### Description

Retrieves the asset path of the nearest Prefab instance root the specified object is part of.

The method will look in the Transform hierarchy for the GameObject or its nearest ancestor which is the root GameObject of any Prefab instance and return the asset path of that Prefab Asset.  
  
For a Prefab Variant, the variant is returned, and not its base.  
  
The method returns null if the object is not part of a Prefab instance.
