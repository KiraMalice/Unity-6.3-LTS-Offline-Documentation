---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.AlignRectToDevice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.AlignRectToDevice.html"
source_sha256: 5248408398bda54d83cfbda7433438eca5b98346cdfaceeff4ebd72ffcb7f99d
---

# [GUIUtility](GUIUtility.md).AlignRectToDevice

## Declaration

```csharp
public static Rect AlignRectToDevice(Rect rect);
```

## Declaration

```csharp
public static Rect AlignRectToDevice(Rect rect,
out int widthInPixels,
out int heightInPixels);
```

### Parameters

| Parameter | Description |
| --- | --- |
| local | The local space rectangle that needs to be processed. |
| widthInPixels | Width, in pixel units, of the axis-aligned bounding box that encompasses the aligned points. |
| heightInPixels | Height, in pixel units, of the axis-aligned bounding box that encompasses the aligned points. |

### Returns

**Rect**
The aligned rectangle in local space.

### Description

Align a local space rectangle to the pixel grid.

Aligns the top-left and bottom-right corners of the provided local space rectangle to the pixel grid and returns the local space axis-aligned bounding box that encompasses those points.
