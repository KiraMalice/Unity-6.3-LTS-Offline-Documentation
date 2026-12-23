---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyNodeTypeHandlerBase.GetNodeTypeName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyNodeTypeHandlerBase.GetNodeTypeName.html"
source_sha256: 4b8246f5a1f9a22c996f6aa25f0a73c72c08a7d37a1032b3e0f7c9bfd9f1ce5b
---

# [HierarchyNodeTypeHandlerBase](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.md).GetNodeTypeName

## Declaration

```csharp
public string GetNodeTypeName();
```

### Returns

**string**
The type name of the hierarchy node.

### Description

Get the type name of this hierarchy node type handler.

The returned type name is expected to never change during the lifetime of the handler.
This is important for serialization and other purposes.
