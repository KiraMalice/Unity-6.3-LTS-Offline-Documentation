---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityHierarchy.RefreshNodeFrames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityHierarchy.RefreshNodeFrames.html"
source_sha256: f39945c66f5ade67299af15b3ac6b5cad7772e42e07e8ea0520b2da8a187f3de
---

# [AccessibilityHierarchy](Accessibility.AccessibilityHierarchy.md).RefreshNodeFrames

## Declaration

```csharp
public void RefreshNodeFrames();
```

### Description

Refreshes the [AccessibilityNode.frame](Accessibility.AccessibilityNode-frame.md) of all nodes in the accessibility hierarchy.

This is a convenience method that updates the [AccessibilityNode.frame](Accessibility.AccessibilityNode-frame.md) of all nodes in the
accessibility hierarchy based on [AccessibilityNode.frameGetter](Accessibility.AccessibilityNode-frameGetter.md) and notifies the screen reader
of these updates by calling [IAccessibilityNotificationDispatcher.SendLayoutChanged](Accessibility.IAccessibilityNotificationDispatcher.SendLayoutChanged.md)
(with a `null` parameter).
  
  
Call this method when most or all of the nodes on the screen require a layout update. For example, when the
user scrolls the application's interface, or when the orientation of the screen changes.
  
  
**Note**: For nodes with no [AccessibilityNode.frameGetter](Accessibility.AccessibilityNode-frameGetter.md) set, this method resets their
[AccessibilityNode.frame](Accessibility.AccessibilityNode-frame.md) to [Rect.zero](Rect-zero.md).
