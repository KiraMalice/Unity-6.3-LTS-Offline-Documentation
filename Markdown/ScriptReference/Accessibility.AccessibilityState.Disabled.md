---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityState.Disabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityState.Disabled.html"
source_sha256: 7d84605c5b447841746f7732c30900ae603f3ca6ad177a345408ef7565f6d7a7
---

# [AccessibilityState](Accessibility.AccessibilityState.md).Disabled

## Declaration

```csharp

```

### Description

The visual element represented by the accessibility node is currently disabled and does not respond to user
interaction.

This state is purely informative. It indicates the status of the visual element that the node represents.
Setting this state does not prevent the user from interacting with the node (for example, the
[AccessibilityNode.invoked](Accessibility.AccessibilityNode-invoked.md) event is still triggered if the user wants to activate the node).
To prevent user interaction with the visual element represented by the node, make sure it is disabled and
restrict its actions in your accessibility event handlers (for example, return `false` in your event
handler for [AccessibilityNode.invoked](Accessibility.AccessibilityNode-invoked.md)).
  
  
**Platform-specific behavior**

- **Android**: If this role is set on a node, the screen reader announces the node as "disabled".
- **iOS**: If this role is set on a node, the screen reader announces the node as "dimmed".
- **macOS**: If this role is set on a node, the screen reader announces the node as "dimmed".
- **Windows**: If this role is set on a node, the screen reader announces the node as "disabled".
