---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetSortIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetSortIndex.html"
source_sha256: 83c784aa871c0afb9f52abb55d78241252b014f694a6094d222dc0e0883465b3
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).SetSortIndex

## Declaration

```csharp
public bool SetSortIndex(ref Unity.Hierarchy.HierarchyNode node,
int sortIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node to set a sorting index for. |
| sortIndex | The sorting index. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Sets the sorting index for a hierarchy node.
