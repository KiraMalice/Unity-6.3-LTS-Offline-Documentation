---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.Image.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.Image.html"
source_sha256: 86da1dc3aea54924130049778ab09a846705436d0f58bc87368233114c1635c9
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).Image

## Declaration

```csharp

```

### Description

The accessibility node behaves like an image.

If this role is set on a node, the screen reader announces the node as an "image".
  
  
On Windows, if the node represents a clickable image, then it should have a role that supports
[AccessibilityNode.invoked](Accessibility.AccessibilityNode-invoked.md), such as [AccessibilityRole.Button](Accessibility.AccessibilityRole.Button.md), instead of this
role.
