---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.AddNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.AddNode.html"
source_sha256: 214ad627d12c7c3f3743d1833598383708274d9fa9749801343846dcaa3fbdb1
---

# [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md).AddNode

## Declaration

```csharp
public Accessibility.AccessibilityNode AddNode(string label,
Accessibility.AccessibilityNode parent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | A label that succinctly describes the node. |
| parent | The parent of the new node, or `null` if the node should be placed at the root level. |

### Returns

**AccessibilityNode**
The node created and added to the accessibility hierarchy.

### Description

Creates a new [AccessibilityNode](Accessibility.AccessibilityNode.md) with the given label and adds it to the hierarchy under the
given parent.
