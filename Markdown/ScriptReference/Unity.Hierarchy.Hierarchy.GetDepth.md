---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.GetDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.GetDepth.html"
source_sha256: a16c5f714b38b1170618137aa094cbdf03d063208b8ff31c5363fd4de0cd13f4
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).GetDepth

## Declaration

```csharp
public int GetDepth(ref Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |

### Returns

**int**
The depth of the hierarchy node. A value of -1 indicates the root node. A value of 0 indicates direct child nodes of the root node. A value of 1 indicates child nodes of the root node's direct children, and then their children have a value of 2 and so on.

### Description

Determines the depth of a node.
