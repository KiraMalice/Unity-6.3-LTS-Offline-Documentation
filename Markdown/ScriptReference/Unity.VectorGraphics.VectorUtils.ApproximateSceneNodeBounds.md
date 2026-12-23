---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.ApproximateSceneNodeBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.ApproximateSceneNodeBounds.html"
source_sha256: 6b22c9d25af11588d2ab78e45339fb13023af05e8abe89a5bbbd4f97e481e547
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).ApproximateSceneNodeBounds

## Declaration

```csharp
public static Rect ApproximateSceneNodeBounds(Unity.VectorGraphics.SceneNode root);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The root node of the hierarchy to computes the bounds from |

### Returns

**Rect**
An approximation of the root hierarchy axis-aligned bounding-box

### Description

Computes a rough approximation of the node hierarchy bounds.

This will use the control point positions as a rough estimate of the bounds for the paths and shapes.
