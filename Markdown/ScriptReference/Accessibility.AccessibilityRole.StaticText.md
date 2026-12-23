---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.StaticText.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.StaticText.html"
source_sha256: 06777baa96787c1320da52913f3923cd242f9706b97ec8c4c5df878d8f0a8937
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).StaticText

## Declaration

```csharp

```

### Description

The accessibility node behaves like static text that can't change.

On macOS, if this role is set on a node that has a [AccessibilityNode.label](Accessibility.AccessibilityNode-label.md) assigned, the
screen reader announces the node as a "text". On other platforms, this role does not affect the node's
announcement but provides the screen reader with semantic information about the node.
  
  
On Windows and macOS, if this role is set on a node without a label, the screen reader ignores the node.
