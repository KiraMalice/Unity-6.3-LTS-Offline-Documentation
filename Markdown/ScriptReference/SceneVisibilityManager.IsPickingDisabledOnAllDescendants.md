---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.IsPickingDisabledOnAllDescendants.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.IsPickingDisabledOnAllDescendants.html"
source_sha256: cde65608a5df8f6ebd6c8d1bf2f8468ba998f919c90382af0bfe47dfd93455bd
---

# [SceneVisibilityManager](SceneVisibilityManager.md).IsPickingDisabledOnAllDescendants

## Declaration

```csharp
public bool IsPickingDisabledOnAllDescendants(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | Scene to check. |

### Returns

**bool**
Returns true if all descendants have picking disabled.

### Description

Checks whether all the descendants of a GameObject have picking disabled.

---

## Declaration

```csharp
public bool IsPickingDisabledOnAllDescendants(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject to check. |

### Returns

**bool**
Returns true if all root GameObjects of the Scene and all their descendants have picking disabled.

### Description

Checks whether root GameObjects, and all their descendants, have picking disabled in a scene.
