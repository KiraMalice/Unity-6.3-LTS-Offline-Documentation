---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.DisablePicking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.DisablePicking.html"
source_sha256: e8b07e86a56502ba2f6c4181af9649495866f49b3ddde1655a52ff23aabcf5bc
---

# [SceneVisibilityManager](SceneVisibilityManager.md).DisablePicking

## Declaration

```csharp
public void DisablePicking(GameObject gameObject,
bool includeDescendants);
```

## Declaration

```csharp
public void DisablePicking(GameObject[] gameObjects,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject on which to disable picking. |
| includeDescendants | Whether to include descendants. |
| gameObjects | Array of GameObjects on which to disable picking. |

### Description

Disables picking on a GameObject, or an Array of GameObjects, and their descendants.

---

## Declaration

```csharp
public void DisablePicking(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | Scene containing GameObjects on which to disable picking. |

### Description

Disables picking on all GameObjects in a Scene.
