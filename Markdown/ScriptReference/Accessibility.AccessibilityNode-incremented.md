---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-incremented.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-incremented.html"
source_sha256: 6b07f8d8a09cd00df4eb8705a99fa8f70d8944aa3d368e12377a2f8e78ea3425
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).incremented

## Declaration

```csharp

```

### Description

Event invoked when the user performs an "increment" action when focused on the accessibility node.

Subscribe to this event if the node has the role [AccessibilityRole.Slider](Accessibility.AccessibilityRole.Slider.md).
  
  
Your callback should increment the value of the visual element represented by the node as well as the node's
[AccessibilityNode.value](Accessibility.AccessibilityNode-value.md) by an appropriate amount.
  
  
On iOS and macOS, if your callback does not change the node's value (which might happen, for example, if the
slider represented by the node is already at its maximum value), the screen reader indicates to the user
that value adjustment cannot continue due to a border or boundary.
  
  
**Notes**

- On macOS, this event is only triggered for nodes with the role [AccessibilityRole.Slider](Accessibility.AccessibilityRole.Slider.md).
- On Windows, this event is only triggered for nodes with the role [AccessibilityRole.Slider](Accessibility.AccessibilityRole.Slider.md) whose [AccessibilityNode.value](Accessibility.AccessibilityNode-value.md) contains a number.
