---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryNode.html"
source_sha256: af0156c5d71a780a4fa1902468b7dc8959db62c8008ca0fa380ed6cf4eb28668
---

# IQueryNode

interface in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Interface representing a query node.

### Properties

| Property | Description |
| --- | --- |
| [children](Search.IQueryNode-children.md) | The node's children. Can be null. |
| [identifier](Search.IQueryNode-identifier.md) | A string representing this node and its children. |
| [leaf](Search.IQueryNode-leaf.md) | True if this node is a leaf. A leaf doesn't have any children. |
| [parent](Search.IQueryNode-parent.md) | Parent of this node. Null if this node is the root. |
| [skipped](Search.IQueryNode-skipped.md) | True if this node is skipped during evaluation. A node can be skipped if the QueryEngine was configured to skip unsupported nodes instead of generating errors. |
| [token](Search.IQueryNode-token.md) | The token used to build this node. |
| [type](Search.IQueryNode-type.md) | The node's type. |

### Public Methods

| Method | Description |
| --- | --- |
| [QueryHashCode](Search.IQueryNode.QueryHashCode.md) | Returns a hashcode for this node. Multiple nodes can have the same hashcode if they have the same identifier. |
