---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.GetLowestCommonAncestor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.GetLowestCommonAncestor.html"
source_sha256: 912f37400af980c31e329b6b84f7543434b49dbc096012526206b4cc51481d5a
---

# [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md).GetLowestCommonAncestor

## Declaration

```csharp
public Accessibility.AccessibilityNode GetLowestCommonAncestor(Accessibility.AccessibilityNode firstNode,
Accessibility.AccessibilityNode secondNode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| firstNode | The first node to find the lowest common ancestor of. |
| secondNode | The second node to find the lowest common ancestor of. |

### Returns

**AccessibilityNode**
The lowest common ancestor of the two given nodes, or `null` if they don't have a common
ancestor.

### Description

Retrieves the lowest common ancestor of two nodes in the accessibility hierarchy.

The lowest common ancestor is the node that both nodes share in their path to the root node of their branch
in the hierarchy.
