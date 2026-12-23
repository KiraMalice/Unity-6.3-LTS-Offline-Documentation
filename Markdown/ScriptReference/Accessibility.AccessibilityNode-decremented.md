---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-decremented.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-decremented.html"
source_sha256: 9d643a9ac8a170470d580ce82e9fcefd857054197376b07660d6afa613082b04
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).decremented

## Declaration

```csharp

```

### Description

Event invoked when the user performs a "decrement" action when focused on the accessibility node.

Subscribe to this event if the node has the role [AccessibilityRole.Slider](Accessibility.AccessibilityRole.Slider.md).
  
  
Your callback should decrement the value of the visual element represented by the node as well as the node's
[AccessibilityNode.value](Accessibility.AccessibilityNode-value.md) by an appropriate amount.
  
  
On iOS and macOS, if your callback does not change the node's value (which might happen, for example, if the
slider represented by the node is already at its minimum value), the screen reader indicates to the user
that value adjustment cannot continue due to a border or boundary.
  
  
**Notes**

- On macOS, this event is only triggered for nodes with the role [AccessibilityRole.Slider](Accessibility.AccessibilityRole.Slider.md).
- On Windows, this event is only triggered for nodes with the role [AccessibilityRole.Slider](Accessibility.AccessibilityRole.Slider.md) whose [AccessibilityNode.value](Accessibility.AccessibilityNode-value.md) contains a number.
