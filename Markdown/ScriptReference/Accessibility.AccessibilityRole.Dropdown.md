---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.Dropdown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.Dropdown.html"
source_sha256: 451cb29ccc4523f095d4c984b58830363b96e172dcd14e45b7e97d5a8bed7b40
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).Dropdown

## Declaration

```csharp

```

### Description

The accessibility node behaves like a dropdown list.

**Platform-specific behavior**

- **Android**: If this role is set on a node, the screen reader announces the node as a "button". After a short pause, it provides instructions on how to open it. If the node has [AccessibilityState.Expanded](Accessibility.AccessibilityState.Expanded.md) set, the screen reader reads "expanded" before announcing the node's label. Otherwise, it reads "collapsed".
- **iOS**: This role has no effect.
- **macOS**: If this role is set on a node, the screen reader announces the node as a "pop up button". After a short pause, it provides instructions on how to open it. If the node has [AccessibilityState.Expanded](Accessibility.AccessibilityState.Expanded.md) set, the screen reader reads "expanded" after announcing the node's label. Otherwise, it reads "collapsed".
- **Windows**: If this role is set on a node, the screen reader announces the node as a "combo box". If the node has [AccessibilityState.Expanded](Accessibility.AccessibilityState.Expanded.md) set, the screen reader reads "expanded" after announcing the node's label. Otherwise, it reads "collapsed".

Subscribe to the [AccessibilityNode.invoked](Accessibility.AccessibilityNode-invoked.md) event to inform the screen reader that the node can
be activated, and perform an appropriate action when the user activates it, such as opening the dropdown
represented by the node.
  
  
For proper functionality, a dropdown's child nodes must have [AccessibilityRole.Button](Accessibility.AccessibilityRole.Button.md) or
[AccessibilityRole.Toggle](Accessibility.AccessibilityRole.Toggle.md) assigned.
  
  
Set [AccessibilityState.Selected](Accessibility.AccessibilityState.Selected.md) on the child node representing the selected option to inform
the screen reader of which option is currently selected.
