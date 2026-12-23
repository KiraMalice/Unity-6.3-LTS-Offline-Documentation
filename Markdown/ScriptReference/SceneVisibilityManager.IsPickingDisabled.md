---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.IsPickingDisabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.IsPickingDisabled.html"
source_sha256: c99f23e612f1bf7a304147c37709a66394473ebe2e5f60602f74b275b6666be0
---

# [SceneVisibilityManager](SceneVisibilityManager.md).IsPickingDisabled

## Declaration

```csharp
public bool IsPickingDisabled(GameObject gameObject,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject to check. |
| includeDescendants | Specify true to check the GameObject and all its descendants. Set to false to check the GameObject. |

### Returns

**bool**
When includeDescendants is true, this method returns true when the GameObject and all its descendants have picking disabled. When includeDescendants is false, this method returns true when the GameObject has picking disabled.

### Description

Checks the picking state of a GameObject and, optionally, its descendants.

When includeDescendants is true, this method returns true when the GameObject and all its descendants have picking disabled. When includeDescendants is false, this method returns true when the GameObject is hidden.
