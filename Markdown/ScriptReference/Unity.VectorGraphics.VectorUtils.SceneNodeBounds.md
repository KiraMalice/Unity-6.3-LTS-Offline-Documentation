---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.SceneNodeBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.SceneNodeBounds.html"
source_sha256: e92d8f9a01e65c080edb3e7e3ff919c77f1a363454fb7c36c8ebfc1a7f722db7
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).SceneNodeBounds

## Declaration

```csharp
public static Rect SceneNodeBounds(Unity.VectorGraphics.SceneNode root);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The root node of the hierarchy to computes the bounds from |

### Returns

**Rect**
An approximation of the node hierarchy axis-aligned bounding-box

### Description

Computes a pretty accurate approximation of the scene bounds.

This will properly evaluate the bounds of the paths and shapes, but will ignore the paths stroke widths.
