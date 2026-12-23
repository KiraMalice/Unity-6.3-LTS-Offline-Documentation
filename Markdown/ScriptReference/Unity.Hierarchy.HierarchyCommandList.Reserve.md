---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.Reserve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.Reserve.html"
source_sha256: f777e3a47bce54ca68b3e9c5dd3b1483420fa04dac185ef96ea58024b9f53884
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).Reserve

## Declaration

```csharp
public bool Reserve(int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | The number of nodes to reserve memory for. |

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Reserves memory for nodes to use. Use this to avoid memory allocation hits when you add batches of nodes.
