---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-label.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-label.html"
source_sha256: e75835d47813fca1542fef59bff91e645891ab85ea33beb3cf3e0b8c9a101e17
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).label

## Declaration

```csharp
public string label;
```

### Description

A short description of the accessibility node.

The node's label should provide a concise, human-readable description of the visual element represented by
the node.
  
  
The label is essential to screen reader users because it provides the text that the screen reader announces
when a user focuses on the node to communicate the purpose or content of the visual element that the node
represents.
  
  
Generally, all accessibility nodes should have an appropriate label. Nodes with an empty label can cause
unwanted screen reader behavior.
  
  
A good label is short, informative, and does not include the node's type. For example, the label for a Save
button should be "Save", not "Save button". To ensure proper screen reader intonation, start the label with
a capital letter and avoid ending it with a period.
  
  
The label works in tandem with other node properties to provide a comprehensive experience to the user.
While the label provides the main identifier of the accessibility node, additional information can be
supplied through properties such as the [AccessibilityNode.value](Accessibility.AccessibilityNode-value.md),
[AccessibilityNode.hint](Accessibility.AccessibilityNode-hint.md), [AccessibilityNode.role](Accessibility.AccessibilityNode-role.md) and
[AccessibilityNode.state](Accessibility.AccessibilityNode-state.md).
