---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElementExtensions.ChangeCoordinatesTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElementExtensions.ChangeCoordinatesTo.html"
source_sha256: 4134cda36cca98acef5ed46e262d906ebad85ceb6c20363d897b06d38a048f07
---

# [VisualElementExtensions](UIElements.VisualElementExtensions.md).ChangeCoordinatesTo

## Declaration

```csharp
public static Vector2 ChangeCoordinatesTo(UIElements.VisualElement src,
UIElements.VisualElement dest,
Vector2 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The element to use as a reference as the source local space. |
| dest | The element to use as a reference as the destination local space. |
| point | The point to transform, in the local space of the source element. |

### Returns

**Vector2**
A point in the local space of destination element.

### Description

Transforms a point from the local space of an element to the local space of another element.

Attach both elements to a panel. Each element must have a valid [VisualElement.layout](UIElements.VisualElement-layout.md).
Otherwise, this method might return invalid results.

---

## Declaration

```csharp
public static Rect ChangeCoordinatesTo(UIElements.VisualElement src,
UIElements.VisualElement dest,
Rect rect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The element to use as a reference as the source local space. |
| dest | The element to use as a reference as the destination local space. |
| rect | The rectangle to transform, in the local space of the source element. |

### Returns

**Rect**
A rectangle in the local space of destination element.

### Description

Transforms a rectangle from the local space of an element to the local space of another element.

Attach both elements to a panel. Each element must have a valid [VisualElement.layout](UIElements.VisualElement-layout.md).
Otherwise, this method might return invalid results.
