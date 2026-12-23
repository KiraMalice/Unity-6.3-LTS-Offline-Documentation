---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsPartOfRegularPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsPartOfRegularPrefab.html"
source_sha256: a8f6d8e5c586c031bf72e2bb50d55607ab39c6426f00c795cfa4aba19123cb3b
---

# [PrefabUtility](PrefabUtility.md).IsPartOfRegularPrefab

## Declaration

```csharp
public static bool IsPartOfRegularPrefab(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**bool**
True if the object is part of a regular Prefab.

### Description

Returns true if the given object is part of a regular Prefab instance or Prefab Asset.

Returns false is the object is part of a Model Prefab or Prefab Variant.  
  
An object is part of a regular Prefab instance if it has a regular Prefab as its outermost Prefab instance root. To get the outermost Prefab instance root, use [GetOutermostPrefabInstanceRoot](PrefabUtility.GetOutermostPrefabInstanceRoot.md).  
  
For prefab contents loaded in prefab editing mode, this method doesn't check the prefab asset the loaded contents are loaded from, since these prefab contents are loaded into a preview scene and are not part of an asset while being edited in prefab editing mode. This means that for prefab contents in prefab editing mode, the method only returns true for objects that are part of a regular prefab instance. To check if an object is part of the prefab's contents in prefab editing mode, use [PrefabStage.IsPartOfPrefabContents](SceneManagement.PrefabStage.IsPartOfPrefabContents.md).
