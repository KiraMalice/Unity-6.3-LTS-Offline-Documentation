---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityRole.SearchField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityRole.SearchField.html"
source_sha256: 34f87e768a5e4c842d5f7597779698db0f5cabb8905913bd983d8a7041895233
---

# [AccessibilityRole](Accessibility.AccessibilityRole.md).SearchField

## Declaration

```csharp

```

### Description

The accessibility node behaves like a search field.

**Platform-specific behavior**

- **Android**: This role does not affect the node's announcement but provides the screen reader with semantic information about the node.
- **iOS**: If this role is set on a node, the screen reader announces the node as a "search field".
- **macOS**: If this role is set on a node, the screen reader announces the node as a "search text field".
- **Windows**: If this role is set on a node, the screen reader announces the node as "edit". The resulting behavior of this role is identical to that of [AccessibilityRole.TextField](Accessibility.AccessibilityRole.TextField.md).

On Android, subscribe to the [AccessibilityNode.invoked](Accessibility.AccessibilityNode-invoked.md) event to put the search field into edit
mode when the user activates it, so that it can receive hardware keyboard input.
  
On Windows and macOS, subscribe to the [AccessibilityNode.focusChanged](Accessibility.AccessibilityNode-focusChanged.md) event to select the
search field represented by the node when the user navigates to it, so that it can receive keyboard input.
