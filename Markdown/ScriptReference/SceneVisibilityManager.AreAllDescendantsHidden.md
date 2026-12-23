---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.AreAllDescendantsHidden.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.AreAllDescendantsHidden.html"
source_sha256: d1fcc6f4072e8fa76ae976faf1a1fdd14fb01a42b0bf1a41c68cbb4ec2075dab
---

# [SceneVisibilityManager](SceneVisibilityManager.md).AreAllDescendantsHidden

## Declaration

```csharp
public bool AreAllDescendantsHidden(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject to check. |

### Returns

**bool**
Returns true if all descendants are hidden.

### Description

Checks whether all the descendants of a GameObject are hidden.

---

## Declaration

```csharp
public bool AreAllDescendantsHidden(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | Scene to check. |

### Returns

**bool**
Returns true if all root GameObjects of the Scene and all their descendants are hidden.

### Description

Checks whether root GameObjects, and all their descendants, are hidden in a Scene.
