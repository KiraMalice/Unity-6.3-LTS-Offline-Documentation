---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.Add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.Add.html"
source_sha256: 5d593933102ca6b7dcb47758d45b589142a8e359d37f1b2e1269d6f5b7f0a14b
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).Add

## Declaration

```csharp
public Unity.Hierarchy.HierarchyNode Add(ref Unity.Hierarchy.HierarchyNode parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| parent | The parent of the hierarchy node to add. |

### Returns

**HierarchyNode**
A hierarchy node.

### Description

Adds a new node that has a specified parent node to the hierarchy.

---

## Declaration

```csharp
public HierarchyNode[] Add(ref Unity.Hierarchy.HierarchyNode parent,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| parent | The parent of the hierarchy nodes. |
| count | The number of nodes to create. |

### Returns

**HierarchyNode[]**
An array of hierarchy nodes.

### Description

Adds multiple new nodes that have a specified parent node to the hierarchy.

---

## Declaration

```csharp
public void Add(ref Unity.Hierarchy.HierarchyNode parent,
Span<HierarchyNode> outNodes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| parent | The parent of the hierarchy nodes. |
| outNodes | The span of nodes to fill with new nodes. |

### Description

Adds multiple new nodes that have a specified parent node to the hierarchy.
