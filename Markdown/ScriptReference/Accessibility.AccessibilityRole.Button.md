---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.Button.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.Button.html"
source_sha256: e768685a9bf9f954e90f25ae4cd6712088ce0d1e1fb00dd72f81546d14fd041d
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).Button

## Declaration

```csharp

```

### Description

The accessibility node behaves like a button.

If this role is set on a node, the screen reader announces the node as a "button". On Android and macOS,
after a short pause, it also provides instructions on how to activate the node.
  
  
Subscribe to the [AccessibilityNode.invoked](Accessibility.AccessibilityNode-invoked.md) event to inform the screen reader that the node can
be activated, and perform an appropriate action when the user activates it, such as invoking the button
represented by the node.
