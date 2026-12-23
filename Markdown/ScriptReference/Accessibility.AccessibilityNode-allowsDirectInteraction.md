---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-allowsDirectInteraction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-allowsDirectInteraction.html"
source_sha256: 8efc62dc701e68af8e9d7ce3d582c8d5a7fb81606cb78818cc930290ae90986d
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).allowsDirectInteraction

## Declaration

```csharp
public bool allowsDirectInteraction;
```

### Description

Whether the accessibility node allows direct touch interaction while the screen reader is active.

This property controls whether the node can be interacted with using standard gestures, bypassing the screen
reader. This is useful for elements such as a piano keyboard, a drawing canvas, or gameplay that requires
quick or complex gestures.
  
  
If this property is set to `true`, the screen reader provides instructions on how to enable direct touch.
The user can then directly interact with the user interface area corresponding to the node's
[AccessibilityNode.frame](Accessibility.AccessibilityNode-frame.md) without the screen reader interfering.
  
  
If this property is set to `true` and the node does not have a [AccessibilityNode.label](Accessibility.AccessibilityNode-label.md), the
screen reader announces the node as a "direct touch area".
  
  
Generally, accessibility nodes should have this property set to `false` to ensure that the screen reader
can provide the necessary context and instructions to the user. Only set this property to `true` in cases
where the user experience would be significantly impaired by the screen reader's interference, and where the
user can still understand and interact with the content of the direct touch area without the screen reader's
assistance.
  
  
If necessary, use the [AccessibilityNode.hint](Accessibility.AccessibilityNode-hint.md) property to provide users with instructions on
how to interact with the content of the node when direct interaction is enabled.
  
  
**Platform support**: This property is only supported on iOS.
