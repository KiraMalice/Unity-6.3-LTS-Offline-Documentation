---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.GetNodeTypeHandlerBase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.GetNodeTypeHandlerBase.html"
source_sha256: 35982ad35f5ec50d52725bec0b0c6d3fad4f1eaa7fc88ac3965083007263b56d
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).GetNodeTypeHandlerBase

## Declaration

```csharp
public T GetNodeTypeHandlerBase();
```

### Returns

**T**
The hierarchy node type handler instance for that type if already created, `null` otherwise.

### Description

Gets a hierarchy node type handler instance from this hierarchy.

---

## Declaration

```csharp
public Unity.Hierarchy.HierarchyNodeTypeHandlerBase GetNodeTypeHandlerBase(ref Unity.Hierarchy.HierarchyNode node);
```

### Returns

**HierarchyNodeTypeHandlerBase**
If the node has a type, the hierarchy node type handler base instance, `null` otherwise.

### Description

Gets the node type handler instance for the specified node from this hierarchy.

---

## Declaration

```csharp
public Unity.Hierarchy.HierarchyNodeTypeHandlerBase GetNodeTypeHandlerBase(string nodeTypeName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nodeTypeName | The node type name. |

### Returns

**HierarchyNodeTypeHandlerBase**
If the node type name matches a registered node type handler, the hierarchy node type handler base instance, `null` otherwise.

### Description

Gets the node type handler instance for the specified node type name from this hierarchy.
