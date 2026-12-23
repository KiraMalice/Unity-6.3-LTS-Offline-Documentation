---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.Remove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.Remove.html"
source_sha256: 383205e4eeb6e643936308c4db827faea18b182acc7f0017d61048f56169cd5f
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).Remove

## Declaration

```csharp
public bool Remove(ref Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node to remove. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Removes a node from the hierarchy.
