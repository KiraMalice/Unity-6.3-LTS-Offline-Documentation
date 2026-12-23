---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.ContainsPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.ContainsPoint.html"
source_sha256: af9712b1fad132ef19ebe16deb0bd12bec045c0873ef3a9df78a692ebbe927f0
---

# [VisualElement](UIElements.VisualElement.md).ContainsPoint

## Declaration

```csharp
public bool ContainsPoint(Vector2 localPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPoint | The point in the local space of the element. |

### Returns

**bool**
Returns true if the point is contained within the element's layout. Otherwise, returns false.

### Description

Checks if the specified point intersects with this VisualElement's layout.

Unity calls this method to find out what elements are under a cursor (such as a mouse).
Do not rely on this method to perform invalidation,
since Unity might cache results or skip some invocations of this method for performance reasons.
By default, a VisualElement has a rectangular area. Override this method in your VisualElement subclass to customize this behaviour.
