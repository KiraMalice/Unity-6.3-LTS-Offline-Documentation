---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsPartOfVariantPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsPartOfVariantPrefab.html"
source_sha256: e430ae7d692d0ed634427382f5a209ac78f070e615cbe5b781a1764d722c5604
---

# [PrefabUtility](PrefabUtility.md).IsPartOfVariantPrefab

## Declaration

```csharp
public static bool IsPartOfVariantPrefab(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**bool**
True if the object is part of a Prefab Variant.

### Description

Returns true if the given object is part of a Prefab Variant Asset or Prefab Variant instance.

An object is part of a Prefab Variant instance if it has a Prefab Variant as its outermost Prefab instance root. To get the outermost Prefab instance root, use [GetOutermostPrefabInstanceRoot](PrefabUtility.GetOutermostPrefabInstanceRoot.md).  
  
For prefab contents loaded in prefab editing mode, this method doesn't check the prefab asset the loaded contents are loaded from, since these prefab contents are loaded into a preview scene and are not part of an asset while being edited in prefab editing mode. This means that for prefab contents in prefab editing mode, the method only returns true for objects are part of a prefab variant instance. To check if an object is part of the prefab's contents in prefab editing mode, use [PrefabStage.IsPartOfPrefabContents](SceneManagement.PrefabStage.IsPartOfPrefabContents.md).
