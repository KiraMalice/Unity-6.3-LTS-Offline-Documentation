---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.SortChildrenRecursive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.SortChildrenRecursive.html"
source_sha256: 475ce1116a94431fe261b849d3cfca0f961fb39dbbbef736bbd39eb4e8b9ee23
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).SortChildrenRecursive

## Declaration

```csharp
public bool SortChildrenRecursive(ref Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node with child nodes to sort by their index. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Recursively sorts the child nodes of a hierarchy node by their sort index.
