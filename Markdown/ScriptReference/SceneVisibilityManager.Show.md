---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.Show.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.Show.html"
source_sha256: 6dc850c16bd05f1547367242376f9cea560010da094e5def90c4064a017ed6a4
---

# [SceneVisibilityManager](SceneVisibilityManager.md).Show

## Declaration

```csharp
public void Show(GameObject gameObject,
bool includeDescendants);
```

## Declaration

```csharp
public void Show(GameObject[] gameObjects,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject to show. |
| gameObjects | Array of GameObjects to show. |
| includeDescendants | Whether to include descendants. |

### Description

Shows a GameObject, or an array of GameObjects, and its descendants.

---

## Declaration

```csharp
public void Show(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | Scene containing GameObjects to show. |

### Description

Shows all GameObjects in scene.
