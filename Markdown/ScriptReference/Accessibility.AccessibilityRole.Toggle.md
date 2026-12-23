---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.Toggle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.Toggle.html"
source_sha256: bad8fe005843626081aa06d44a56d8f2b1950e4a747e77b53f9753f09b486047
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).Toggle

## Declaration

```csharp

```

### Description

The accessibility node behaves like a toggle.

**Platform-specific behavior**

- **Android**: If this role is set on a node, the screen reader announces the node as a "switch". After a short pause, it provides instructions on how to toggle it. If the node has [AccessibilityState.Selected](Accessibility.AccessibilityState.Selected.md) set, the screen reader reads "on" before announcing the node's label. Otherwise, it reads "off".
- **iOS**: If this role is set on a node, the screen reader announces the node as a "switch button". After a short pause, it provides instructions on how to toggle it. If the node has [AccessibilityState.Selected](Accessibility.AccessibilityState.Selected.md) set, the screen reader reads "selected" before announcing the node's label. Otherwise, it does not read the node's state.
- **macOS**: If this role is set on a node, the screen reader announces the node as a "checkbox". After a short pause, it provides instructions on how to toggle it. If the node has [AccessibilityState.Selected](Accessibility.AccessibilityState.Selected.md) set, the screen reader reads "checked" after announcing the node's label. Otherwise, it reads "unchecked".
- **Windows**: If this role is set on a node, the screen reader announces the node as a "checkbox". If the node has [AccessibilityState.Selected](Accessibility.AccessibilityState.Selected.md) set, the screen reader reads "checked" after announcing the node's label. Otherwise, it reads "unchecked".

Subscribe to the [AccessibilityNode.invoked](Accessibility.AccessibilityNode-invoked.md) event to inform the screen reader that the node can
be activated, and perform an appropriate action when the user activates it, such as changing the value of
the toggle represented by the node.
  
  
**Platform support**: On iOS, this role is only supported starting with iOS 17.
