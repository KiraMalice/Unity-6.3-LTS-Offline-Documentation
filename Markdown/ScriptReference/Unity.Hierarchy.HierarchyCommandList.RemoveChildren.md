---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.RemoveChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.RemoveChildren.html"
source_sha256: ba34faa3fa8d4e54f153af230a234868ec2ef9a77060bea3f05b673fecc53f2d
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).RemoveChildren

## Declaration

```csharp
public bool RemoveChildren(ref Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Recursively removes all children of a node.
