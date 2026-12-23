---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityState.Expanded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityState.Expanded.html"
source_sha256: f352d7a41ad3e43060440845bee2d0466adbd79f13f053b0894b28a3836e04a5
---

# [AccessibilityState](Accessibility.AccessibilityState.md).Expanded

## Declaration

```csharp

```

### Description

The visual element represented by the accessibility node is currently expanded, such as an expanded dropdown
list or menu.

If this role is set on a node with the role [AccessibilityRole.Dropdown](Accessibility.AccessibilityRole.Dropdown.md), the screen reader
announces the node as "expanded". Otherwise, it announces the node as "collapsed".
  
  
**Notes**

- This state is only supported for nodes with the role [AccessibilityRole.Dropdown](Accessibility.AccessibilityRole.Dropdown.md).
- On macOS, if the role [AccessibilityRole.Dropdown](Accessibility.AccessibilityRole.Dropdown.md) is unset from a node, the screen reader continues to announce the expanded/collapsed state of the node if its new role is compatible with this state. This is a platform limitation.

**Platform support**: This state has no effect on iOS.
