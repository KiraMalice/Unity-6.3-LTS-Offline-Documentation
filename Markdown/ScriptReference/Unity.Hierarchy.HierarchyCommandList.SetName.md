---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetName.html"
source_sha256: d2a678187baa4e679267ffb6604b691b78540a79380c6b8425d4ca7d9849a2ea
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).SetName

## Declaration

```csharp
public bool SetName(ref Unity.Hierarchy.HierarchyNode node,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| name | The name of the node. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Sets a name for a hierarchy node.
