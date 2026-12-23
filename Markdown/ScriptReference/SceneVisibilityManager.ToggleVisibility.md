---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.ToggleVisibility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.ToggleVisibility.html"
source_sha256: 1747b2a2cc83042ee034b6ff294bfc6caa4025cabf565e480f622f7779e451a5
---

# [SceneVisibilityManager](SceneVisibilityManager.md).ToggleVisibility

## Declaration

```csharp
public void ToggleVisibility(GameObject gameObject,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject on which to toggle visibility. |
| includeDescendants | Whether to include descendants. |

### Description

Toggles the visible state of a GameObject.

When includeDescendants is true, a descendant is set to the same visible state as the parent GameObject. When includeDescendants is false, the visibility state of descendants are not affected.
