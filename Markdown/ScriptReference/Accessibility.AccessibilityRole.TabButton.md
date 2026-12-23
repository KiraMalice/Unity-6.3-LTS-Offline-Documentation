---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.TabButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.TabButton.html"
source_sha256: 8b5ff7838809bc9b2b70924ee87e6e276702d9de732420956971bfa05495ecd3
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).TabButton

## Declaration

```csharp

```

### Description

The accessibility node behaves like an item in an ordered list of tabs.

**Platform-specific behavior**

- **Android**: If this role is set on a node, the screen reader announces the node as a "button". After a short pause, it provides instructions on how to activate the node.
- **iOS**: If this role is set on a node and the node's parent has [AccessibilityRole.TabBar](Accessibility.AccessibilityRole.TabBar.md) set, the screen reader announces the node as a "tab". Otherwise, it announces the node as a "button".
- **macOS**: If this role is set on a node, the screen reader announces the node as a "tab". After a short pause, it provides instructions on how to select the node. If the node's parent has [AccessibilityRole.TabBar](Accessibility.AccessibilityRole.TabBar.md) set, the screen reader also announces the tab's position in the tab bar and the total number of tabs in it.
- **Windows**: If this role is set on a node, the screen reader announces the node as a "tab item".

For proper functionality, the parent node of tab button nodes must have
[AccessibilityRole.TabBar](Accessibility.AccessibilityRole.TabBar.md) assigned.
  
  
If the tab represented by the tab button node is selected, assign [AccessibilityState.Selected](Accessibility.AccessibilityState.Selected.md)
to the node to inform the screen reader of which tab is currently selected.
  
  
Subscribe to the [AccessibilityNode.invoked](Accessibility.AccessibilityNode-invoked.md) event to inform the screen reader that the node can
be activated, and perform an appropriate action when the user activates it, such as selecting the tab
represented by the node.
