---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-parent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-parent.html"
source_sha256: 9e37d3fbe373ca18a462c1c6e6c8e35a40c5941ba9abcf2a4f28b9935be2770f
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).parent

## Declaration

```csharp
public Accessibility.AccessibilityNode parent;
```

### Description

The node's parent in the accessibility hierarchy.

If the node is at the root level of the hierarchy, the value of this property is `null`.
  
  
To change the node's parent, call [AccessibilityHierarchy.MoveNode](Accessibility.AccessibilityHierarchy.MoveNode.md) on the hierarchy that the
node belongs to.
