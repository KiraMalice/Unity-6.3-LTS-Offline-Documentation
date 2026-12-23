---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.SetName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.SetName.html"
source_sha256: a78eefa1c9afc6bc05d7559d7f7cd8d0b545f8025e3080f5d70475ecd25186b5
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).SetName

## Declaration

```csharp
public void SetName(ref Unity.Hierarchy.HierarchyNode node,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| name | The name of the node. |

### Description

Sets the name of a hierarchy node.

This operation fails if the node has a handler that does not allow name changes.
