---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.IsPickingDisabledOnAnyDescendant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.IsPickingDisabledOnAnyDescendant.html"
source_sha256: e4bb4001d2d2abeca89eaa7341de760de8b7039f964ca90774706554536661b9
---

# [SceneVisibilityManager](SceneVisibilityManager.md).IsPickingDisabledOnAnyDescendant

## Declaration

```csharp
public bool IsPickingDisabledOnAnyDescendant(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | Scene to check. |

### Returns

**bool**
Returns true when at least one descendant with picking disabled is found.

### Description

Checks whether any descendants have picking disabled.
