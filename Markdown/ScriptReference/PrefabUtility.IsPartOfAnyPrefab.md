---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsPartOfAnyPrefab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsPartOfAnyPrefab.html"
source_sha256: 6f277032ba127a2a89a68f8c38846752381d579b5b4112e1228c1bbd434dba53
---

# [PrefabUtility](PrefabUtility.md).IsPartOfAnyPrefab

## Declaration

```csharp
public static bool IsPartOfAnyPrefab(Object componentOrGameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| componentOrGameObject | The object to check. Must be a component or GameObject. |

### Returns

**bool**
True if the object is part of a Prefab.

### Description

Returns true if the given object is part of a Prefab Asset or Prefab instance.

For prefab contents loaded in prefab editing mode, this method doesn't check the prefab asset the loaded contents are loaded from, since these prefab contents are loaded into a preview scene and are not part of an asset while being edited in prefab editing mode. This means that for prefab contents in prefab editing mode, the method only returns true for objects that are part of a prefab instance. To check if an object is part of the prefab's contents in prefab editing mode, use [PrefabStage.IsPartOfPrefabContents](SceneManagement.PrefabStage.IsPartOfPrefabContents.md).
