---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.EvalNormal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.EvalNormal.html"
source_sha256: a54d17b75ed7fdb991556543afba4f0c95cf98bde97cee38900361bf1035ea5e
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).EvalNormal

## Declaration

```csharp
public static Vector2 EvalNormal(Unity.VectorGraphics.BezierSegment segment,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The curve segment on which to evaluate the normal |
| t | The parametric location on the curve |

### Returns

**Vector2**
The normal of the curve at parametric location "t"

### Description

Evalutes the normal on a curve segment.

A positive normal at a point on the bezier curve is always on the
right side of the forward direction (tangent) of the curve at that point.
