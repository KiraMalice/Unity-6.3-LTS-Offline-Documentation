---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.GetChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.GetChildren.html"
source_sha256: 569b6c1a584212a7160e768a517afd60bd95475ae7af876b8230acb514ff5167
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).GetChildren

## Declaration

```csharp
public HierarchyNode[] GetChildren(ref Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |

### Returns

**HierarchyNode[]**
An array of hierarchy nodes.

### Description

Gets the child nodes of a hierarchy node.

---

## Declaration

```csharp
public int GetChildren(ref Unity.Hierarchy.HierarchyNode node,
Span<HierarchyNode> outChildren);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| outChildren | The span of nodes to fill with child nodes. |

### Returns

**int**
The number of hierarchy node written in the span.

### Description

Gets the child nodes of a hierarchy node.
