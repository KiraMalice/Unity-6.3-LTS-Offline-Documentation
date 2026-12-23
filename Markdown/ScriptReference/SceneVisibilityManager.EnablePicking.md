---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.EnablePicking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.EnablePicking.html"
source_sha256: 712927e362c245c26382717415806bd478e122371f9ad16b8286da0e25d08efd
---

# [SceneVisibilityManager](SceneVisibilityManager.md).EnablePicking

## Declaration

```csharp
public void EnablePicking(GameObject gameObject,
bool includeDescendants);
```

## Declaration

```csharp
public void EnablePicking(GameObject[] gameObjects,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| includeDescendants | Whether to include descendants. |
| gameObject | GameObject on which to enable picking. |
| gameObjects | Array of GameObjects on which to enable picking. |

### Description

Enables picking on a GameObject, or an array of GameObjects, and its descendants.

---

## Declaration

```csharp
public void EnablePicking(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | Scene containing GameObjects on which to enable picking. |

### Description

Enables picking on all GameObjects in a Scene.
