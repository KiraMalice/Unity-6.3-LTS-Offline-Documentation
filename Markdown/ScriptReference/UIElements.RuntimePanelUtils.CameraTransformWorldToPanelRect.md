---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.RuntimePanelUtils.CameraTransformWorldToPanelRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.RuntimePanelUtils.CameraTransformWorldToPanelRect.html"
source_sha256: 9b1d8f863c6db7a59200545b1d78adcfe8bb9674cbe0313782fdaf62fc14ac3c
---

# [RuntimePanelUtils](UIElements.RuntimePanelUtils.md).CameraTransformWorldToPanelRect

## Declaration

```csharp
public static Rect CameraTransformWorldToPanelRect(UIElements.IPanel panel,
Vector3 worldPosition,
Vector2 worldSize,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| panel | The local coordinates reference panel. |
| worldPosition | The world position to transform. |
| worldSize | The world size to transform. The object in the panel will appear to have that size when compared to other 3D objects at neighboring positions. |
| camera | The Camera used for internal WorldToScreen transformation. |

### Returns

**Rect**
A (position, size) Rect in panel coordinates that corresponds to the provided world position
and size.

### Description

Transforms a world position and size (in world units) to their equivalent local position and size
on given panel, using provided camera for internal WorldToScreen transformation.
