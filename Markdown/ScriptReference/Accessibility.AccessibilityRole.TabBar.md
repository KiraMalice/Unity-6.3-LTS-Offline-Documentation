---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.TabBar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.TabBar.html"
source_sha256: ddbab680fd67a36a6d0801776331325f80ec3262530808c0692a0ad6ce2e27f3
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).TabBar

## Declaration

```csharp

```

### Description

The accessibility node behaves like an ordered list of tabs.

Tab bar nodes are specialized container nodes. See [AccessibilityRole.Container](Accessibility.AccessibilityRole.Container.md) for
platform-specific screen reader behavior that is common to both container and tab bar nodes.
  
  
**Platform behavior specific to this role**

- **Android**: This role does not affect the node's announcement but provides the screen reader with semantic information about the node.
- **iOS**: If this role is set on a node, the screen reader announces the node's children as "tabs". It also announces a tab's position in the tab bar and the total number of tabs in it.
- **macOS**: If this role is set on a node, the screen reader announces the node as a "tab group". If the node's children have [AccessibilityRole.TabButton](Accessibility.AccessibilityRole.TabButton.md) set, the screen reader also announces their position in the tab bar and the total number of tabs in it.
- **Windows**: If this role is set on a node, the screen reader announces the node as a "tab".

For proper functionality, tab bar nodes must have a [AccessibilityNode.label](Accessibility.AccessibilityNode-label.md) set, and their
child nodes must have [AccessibilityRole.TabButton](Accessibility.AccessibilityRole.TabButton.md) assigned.
  
  
Set [AccessibilityState.Selected](Accessibility.AccessibilityState.Selected.md) on the child node representing the selected tab to inform the
screen reader of which tab is currently selected.
