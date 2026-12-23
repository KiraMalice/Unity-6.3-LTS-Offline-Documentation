---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-children.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-children.html"
source_sha256: 2561fcf3ed061f1e709b87b0d15ef0b33550a47c0e769a2f87f6a38ef28f2bfb
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).children

## Declaration

```csharp
public IReadOnlyList<AccessibilityNode> children;
```

### Description

The node's children in the accessibility hierarchy.

To add a new child, call [AccessibilityHierarchy.AddNode](Accessibility.AccessibilityHierarchy.AddNode.md) or
[AccessibilityHierarchy.InsertNode](Accessibility.AccessibilityHierarchy.InsertNode.md) on the hierarchy that the node belongs to, passing the node
as the parent. To make an existing node a child of this node, or move a child to a different node, call
[AccessibilityHierarchy.MoveNode](Accessibility.AccessibilityHierarchy.MoveNode.md). To remove a child, call
[AccessibilityHierarchy.RemoveNode](Accessibility.AccessibilityHierarchy.RemoveNode.md).
