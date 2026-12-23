---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityNode-frame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityNode-frame.html"
source_sha256: dc7fb4db4f9e110ea9cba1764a1fc4a8147b0833ce59f86e51d6eeeea42073bd
---

# [AccessibilityNode](Accessibility.AccessibilityNode.md).frame

## Declaration

```csharp
public Rect frame;
```

### Description

The bounding rectangle of the accessibility node in screen coordinates.

The node's frame defines the position and size of the node in screen coordinates. It is essential to screen
reader users, as it provides the coordinates where the screen reader draws its cursor when focused on the
node.
  
  
If the visual element represented by the node is in world space, convert its world coordinates to screen
coordinates in order to set the frame.
  
  
Update the node's frame whenever the position or size of the visual element it represents changes. For
example, when the element is moved, resized, or animated, when the user scrolls the application's interface,
or when the orientation of the screen changes. Ensure that the coordinates of the visual element are
up-to-date before updating the frame by waiting until its layout is finalized. For example, at the end of
the frame in which the layout change occurred.
  
  
The node's frame can be set either through this property or through the
[AccessibilityNode.frameGetter](Accessibility.AccessibilityNode-frameGetter.md) delegate. Using the delegate should simplify the update of the
node's frame by automatically keeping it in sync with the coordinates of the visual element represented by
the node.
  
  
If this property is not set, it gets its value from the [AccessibilityNode.frameGetter](Accessibility.AccessibilityNode-frameGetter.md).
  
  
**Notes**:

- If the node has [AccessibilityNode.isActive](Accessibility.AccessibilityNode-isActive.md) set to `true`, and the frame is outside of the application window, the screen reader may still be able to focus on the node.
- If the frame's size is zero, the screen reader may skip the node and its children even if they have [AccessibilityNode.isActive](Accessibility.AccessibilityNode-isActive.md) set to `true`.
- If the [AccessibilityNode.frameGetter](Accessibility.AccessibilityNode-frameGetter.md) is not set, calling [AccessibilityHierarchy.RefreshNodeFrames](Accessibility.AccessibilityHierarchy.RefreshNodeFrames.md) sets the value of this property to [Rect.zero](Rect-zero.md).
