---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.TryGetNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.TryGetNode.html"
source_sha256: f5739072d9f51fb5b19d841760e5e25a6a0021fd8e86191f105fd2cf3472a64b
---

# [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md).TryGetNode

## Declaration

```csharp
public bool TryGetNode(int id,
out Accessibility.AccessibilityNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The ID of the node to retrieve. |
| node | The valid node with the associated ID, or `null` if no such node exists in this hierarchy. |

### Returns

**bool**
`true` if a node is found and `false` otherwise.

### Description

Tries to retrieve the [AccessibilityNode](Accessibility.AccessibilityNode.md) with the given ID in the hierarchy.
