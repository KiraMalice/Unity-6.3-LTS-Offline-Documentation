---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.Add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.Add.html"
source_sha256: 70a68a5bbe8cbcbb1bf8eb1ef1358ee13db98e25c4845426eaa0ab71e4bdaa1d
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).Add

## Declaration

```csharp
public bool Add(ref Unity.Hierarchy.HierarchyNode parent,
out Unity.Hierarchy.HierarchyNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| parent | The parent of the new node. |
| node | The new node if the command succeeds. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Adds a new node that has a specified parent node to the hierarchy.

---

## Declaration

```csharp
public bool Add(ref Unity.Hierarchy.HierarchyNode parent,
int count,
out HierarchyNode[] nodes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| parent | The parent of the new nodes. |
| count | The number of nodes to create. |
| nodes | The new nodes if the command succeeds. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Adds multiple new nodes that have a specified parent node to the hierarchy.

---

## Declaration

```csharp
public bool Add(ref Unity.Hierarchy.HierarchyNode parent,
Span<HierarchyNode> outNodes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| parent | The parent of the new nodes. |
| outNodes | The span of nodes filled with new nodes if the command succeeds. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Adds multiple new nodes that have a specified parent node to the hierarchy.
