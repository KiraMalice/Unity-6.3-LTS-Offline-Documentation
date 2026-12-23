---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.Isolate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.Isolate.html"
source_sha256: dbb65a418bcced15d719d1f571f62e3c1fb44a3e0dc456d37de282e20acc34c2
---

# [SceneVisibilityManager](SceneVisibilityManager.md).Isolate

## Declaration

```csharp
public void Isolate(GameObject gameObject,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject to isolate. |
| includeDescendants | Whether to include descendants. |

### Description

Isolates a GameObject and its descendants.

If a GameObject is already in Isolation mode when calling this method, the isolated GameObject is hidden.

---

## Declaration

```csharp
public void Isolate(GameObject[] gameObjects,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObjects | Array of GameObjects to isolate. |
| includeDescendants | Whether to include descendants. |

### Description

Isolates an Array of GameObjects and their descendants.

If a GameObject is already in Isolation mode when calling this method, the isolated GameObject is hidden.
