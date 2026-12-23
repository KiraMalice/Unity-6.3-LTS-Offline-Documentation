---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager.IsHidden.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager.IsHidden.html"
source_sha256: d1c5b9ac89b4ff91cbe5b5ec2219b4b90b2925256c06ef6dc0ac24a2b85548cc
---

# [SceneVisibilityManager](SceneVisibilityManager.md).IsHidden

## Declaration

```csharp
public bool IsHidden(GameObject gameObject,
bool includeDescendants);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject to check. |
| includeDescendants | Specify true to check the GameObject and all its descendants. Set to false to check the GameObject. |

### Returns

**bool**
When includeDescendants is true, this method returns true when the GameObject and all its descendants are hidden. When includeDescendants is false, this method returns true when the GameObject is hidden.

### Description

Checks the hidden state of a GameObject and, optionally, its descendants.

When includeDescendants is true, this method returns true when the GameObject and all its descendants are hidden. When includeDescendants is false, this method returns true when the GameObject is hidden.
