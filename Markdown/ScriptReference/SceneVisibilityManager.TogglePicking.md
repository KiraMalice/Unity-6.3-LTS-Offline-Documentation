---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.TogglePicking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.TogglePicking.html"
source_sha256: dffe84918fc62cd3196be021ce6e1578b54a3a13491664252cf0dcbd1be3610e
---

# [SceneVisibilityManager](SceneVisibilityManager.md).TogglePicking

## Declaration

```csharp
public void TogglePicking(GameObject gameObject,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject on which to toggle picking ability. |
| includeDescendants | Whether to include descendants. |

### Description

Toggles the picking ability of a GameObject.

When includeDescendants is true, a descendant is set to the same picking state as the parent GameObject. When includeDescendants is false, the picking state of descendants are not affected.
