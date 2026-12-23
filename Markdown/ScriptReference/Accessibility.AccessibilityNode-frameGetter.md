---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-frameGetter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-frameGetter.html"
source_sha256: 9e0c985b451d4305e22ff56e316ce84523e92aa579832068eab3ebac09122fd3
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).frameGetter

## Declaration

```csharp
public Func<Rect> frameGetter;
```

### Returns

**Func<Rect>**
The calculated frame of the accessibility node, in screen coordinates.

### Description

Delegate that calculates the frame of the accessibility node, automatically keeping it up-to-date.

The node's frame can be set either through this delegate or through the
[AccessibilityNode.frame](Accessibility.AccessibilityNode-frame.md) property. Using this delegate should simplify the update of the node's
frame by automatically keeping it in sync with the coordinates of the visual element represented by the
node.
  
  
If the [AccessibilityNode.frame](Accessibility.AccessibilityNode-frame.md) is not set, it gets its value from this delegate.
  
  
**Note**: If this delegate is not set, calling [AccessibilityHierarchy.RefreshNodeFrames](Accessibility.AccessibilityHierarchy.RefreshNodeFrames.md) sets
the [AccessibilityNode.frame](Accessibility.AccessibilityNode-frame.md) to [Rect.zero](Rect-zero.md).
