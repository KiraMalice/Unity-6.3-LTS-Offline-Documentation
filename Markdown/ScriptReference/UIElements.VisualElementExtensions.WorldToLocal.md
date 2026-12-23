---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElementExtensions.WorldToLocal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElementExtensions.WorldToLocal.html"
source_sha256: af12ad8c1f56cc4efccefbfb50e28a82b8a95c1946df88842beeb56825e198da
---

# [VisualElementExtensions](UIElements.VisualElementExtensions.md).WorldToLocal

## Declaration

```csharp
public static Vector2 WorldToLocal(UIElements.VisualElement ele,
Vector2 p);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ele | The element to use as a reference for the local space. |
| p | The point to transform, in panel coordinates. |

### Returns

**Vector2**
A point in the local space of the element.

### Description

Transforms a point from panel coordinates into the local space of the element.

Attach the element to a panel. The element must have a valid [VisualElement.layout](UIElements.VisualElement-layout.md).
Otherwise, this method might return invalid results.
  
  
If the element's transform contains 3D information, use
`ele.worldTransform.inverse.MultiplyPoint3x4(p)` to get a proper 3D transformation.

---

## Declaration

```csharp
public static Rect WorldToLocal(UIElements.VisualElement ele,
Rect r);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ele | The element to use as a reference for the local space. |
| r | The rectangle to transform, in panel coordinates. |

### Returns

**Rect**
A rectangle in the local space of the element.

### Description

Transforms a rectangle from panel coordinates into the local space of the element.

Attach the element to a panel. The element must have a valid [VisualElement.layout](UIElements.VisualElement-layout.md).
Otherwise, this method might return invalid results.
