---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.Hide.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.Hide.html"
source_sha256: 77b6e8ac570f14e399393bf637b7bd099641d452d9ee19e795ed9a76c992fb8c
---

# [SceneVisibilityManager](SceneVisibilityManager.md).Hide

## Declaration

```csharp
public void Hide(GameObject gameObject,
bool includeDescendants);
```

## Declaration

```csharp
public void Hide(GameObject[] gameObjects,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject to hide. |
| gameObjects | Array of GameObjects to hide. |
| includeDescendants | Whether to also hide descendants. |

### Description

Hides a GameObject, or an Array of GameObjects, and their descendants.

---

## Declaration

```csharp
public void Hide(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | Scene containing GameObjects to hide. |

### Description

Hides all GameObjects in a scene.
