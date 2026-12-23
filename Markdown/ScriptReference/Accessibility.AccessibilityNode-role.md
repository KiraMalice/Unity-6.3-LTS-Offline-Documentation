---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-role.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-role.html"
source_sha256: ee21374680219b04603e448e382556e65a2df8fbc3c48a9997083169007fa0f0
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).role

## Declaration

```csharp
public Accessibility.AccessibilityRole role;
```

### Description

The type of user interface element that the accessibility node represents.

The node's role defines the type or purpose of the visual element represented by the node. It assigns a
semantic meaning to the node, such as a heading, a button, or a toggle, that informs screen readers how to
interact with the node and announce its purpose appropriately.
  
  
For example, on mobile platforms, a node with the role [AccessibilityRole.Button](Accessibility.AccessibilityRole.Button.md) can be
interacted with by performing a double-tap gesture, while a node with the role
[AccessibilityRole.Slider](Accessibility.AccessibilityRole.Slider.md) can be interacted with by performing a swipe gesture. Alternatively,
a node with the role [AccessibilityRole.Header](Accessibility.AccessibilityRole.Header.md) can be used in heading navigation, which allows
users to more efficiently navigate an application by moving from one heading to the next without having to
navigate through all the content in between.
  
  
Setting accurate roles improves the usability and user experience of your user interface by enabling the
screen reader to set clear expectations for the user. A missing role can block the user from interacting
with your application, and an incorrect role can cause confusion and frustration.
  
  
If the role is set, the screen reader might announce it when the user focuses on the node, usually after
reading the node's label and value.
  
  
If the visual element that the node represents has a role that is not covered by any of the predefined
[AccessibilityRole](Accessibility.AccessibilityRole.md)s, use the default value of this property,
[AccessibilityRole.None](Accessibility.AccessibilityRole.None.md), and provide information about the node's purpose and behavior in
properties such as the [AccessibilityNode.label](Accessibility.AccessibilityNode-label.md) and [AccessibilityNode.hint](Accessibility.AccessibilityNode-hint.md).
