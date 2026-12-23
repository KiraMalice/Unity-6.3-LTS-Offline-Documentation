---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.Slider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.Slider.html"
source_sha256: 205ac1241fb5842b9d9186f6bf1ad8452fafae5f5e7351689d777de7b781d417
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).Slider

## Declaration

```csharp

```

### Description

The accessibility node behaves like a slider that allows continuous adjustment through a range of values.

**Platform-specific behavior**

- **Android**: If this role is set on a node, the screen reader announces the node as a "slider". After a short pause, it provides instructions on how to adjust its value.
- **iOS**: If this role is set on a node, the screen reader announces the node as "adjustable". After a short pause, it provides instructions on how to adjust its value.
- **macOS**: If this role is set on a node, the screen reader announces the node as a "slider". After a short pause, it provides instructions on how to interact with it.
- **Windows**: If this role is set on a node, the screen reader announces the node as a "slider".

Subscribe to the [AccessibilityNode.incremented](Accessibility.AccessibilityNode-incremented.md) and
[AccessibilityNode.decremented](Accessibility.AccessibilityNode-decremented.md) events to perform an appropriate action when the user increases
or decreases the node's value, such as changing the value of the slider represented by the node. On Windows,
these events are only triggered for nodes whose [AccessibilityNode.value](Accessibility.AccessibilityNode-value.md) contains a number.
  
On Android and Windows, subscribe to the [AccessibilityNode.focusChanged](Accessibility.AccessibilityNode-focusChanged.md) event to select the
slider represented by the node when the user navigates to it, so that it can receive keyboard input.
