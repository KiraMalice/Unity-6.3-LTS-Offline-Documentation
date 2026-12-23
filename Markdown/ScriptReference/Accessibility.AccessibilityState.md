---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityState.html"
source_sha256: 7e7cae32271060c213c5304bc24a26a71dc57b005a8bbd7eaa374ed10072bf56
---

# AccessibilityState

enumeration

## Declaration

```csharp

```

### Description

Options for defining the state of an [AccessibilityNode](Accessibility.AccessibilityNode.md) to screen readers.

You can use the values in this enumeration to set the [AccessibilityNode.state](Accessibility.AccessibilityNode-state.md). This property
enables screen readers to describe the state of interactive elements, such as whether a checkbox is checked or
whether a button is disabled.
  
  
If the visual element that the node represents has a state that is not represented by an enumeration option, use
the default value, [AccessibilityState.None](Accessibility.AccessibilityState.None.md), and provide information about the node's current state
in properties such as the [AccessibilityNode.value](Accessibility.AccessibilityNode-value.md) and [AccessibilityNode.hint](Accessibility.AccessibilityNode-hint.md).
  
  
Additional resources:

- [Accessibility for mobile applications](../Manual/accessibility.md)
- [Sample project using the accessibility APIs](https://github.com/Unity-Technologies/a11y-public-sample )

### Properties

| Property | Description |
| --- | --- |
| [None](Accessibility.AccessibilityState.None.md) | The accessibility node is not in a predefined state. |
| [Disabled](Accessibility.AccessibilityState.Disabled.md) | The visual element represented by the accessibility node is currently disabled and does not respond to user interaction. |
| [Selected](Accessibility.AccessibilityState.Selected.md) | The visual element represented by the accessibility node is currently selected, such as a selected table row or a selected button in a segmented control. |
| [Expanded](Accessibility.AccessibilityState.Expanded.md) | The visual element represented by the accessibility node is currently expanded, such as an expanded dropdown list or menu. |
