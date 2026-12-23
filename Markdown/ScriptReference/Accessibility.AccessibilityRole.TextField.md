---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.TextField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.TextField.html"
source_sha256: ac06cc3b7db10d0e98122c4ad941396b347c1cee6b178ba4e5a0131c6f965274
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).TextField

## Declaration

```csharp

```

### Description

The accessibility node behaves like a text field.

**Platform-specific behavior**

- **Android**: If this role is set on a node, the screen reader announces the node as an "edit box".
- **iOS**: This role has no effect.
- **macOS**: If this role is set on a node, the screen reader announces the node as a "text".
- **Windows**: If this role is set on a node, the screen reader announces the node as "edit".

On Android, subscribe to the [AccessibilityNode.invoked](Accessibility.AccessibilityNode-invoked.md) event to put the text field into edit
mode when the user activates it, so that it can receive hardware keyboard input.
  
On Windows and macOS, subscribe to the [AccessibilityNode.focusChanged](Accessibility.AccessibilityNode-focusChanged.md) event to select the text
field represented by the node when the user navigates to it, so that it can receive keyboard input.
