---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElementExtensions.LocalToWorld.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElementExtensions.LocalToWorld.html"
source_sha256: 96fa65fa68c1bfa18347688f2a1655178014988ae969dc07286cbf4b8e677bb4
---

# [VisualElementExtensions](UIElements.VisualElementExtensions.md).LocalToWorld

## Declaration

```csharp
public static Vector2 LocalToWorld(UIElements.VisualElement ele,
Vector2 p);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ele | The element to use as a reference for the local space. |
| p | The point to transform, in local space. |

### Returns

**Vector2**
A point in panel coordinates.

### Description

Transforms a point from the local space of the element to panel coordinates.

Attach the element to a panel. The element must have a valid [VisualElement.layout](UIElements.VisualElement-layout.md).
Otherwise, this method might return invalid results.  
  
If the element's transform contains 3D information, use
`ele.worldTransform.MultiplyPoint3x4(p)` to get a proper 3D transformation.

---

## Declaration

```csharp
public static Rect LocalToWorld(UIElements.VisualElement ele,
Rect r);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ele | The element to use as a reference for the local space. |
| r | The rectangle to transform, in local space. |

### Returns

**Rect**
A rectangle in panel coordinates.

### Description

Transforms a rectangle from the local space of the element to panel coordinates.

Attach the element to a panel. The element must have a valid [VisualElement.layout](UIElements.VisualElement-layout.md).
Otherwise, this method might return invalid results.
