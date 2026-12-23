---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-isActive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-isActive.html"
source_sha256: 1e5eedb9b3a74f89cf40ba55bbad6b5d76720a8da5f213d99bc52c930d097574
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).isActive

## Declaration

```csharp
public bool isActive;
```

### Description

Whether the accessibility node is exposed to screen readers. The default value is `true`.

This property controls the visibility of the node to screen readers, ensuring that only relevant elements
are accessible to the user. For example, elements that are covered by a modal view should not be
accessible.
  
  
If this property is set to `false`, the screen reader ignores the node and prevents the user from focusing
on it. This is useful when temporarily disabling the node is preferred over removing it from the hierarchy.
