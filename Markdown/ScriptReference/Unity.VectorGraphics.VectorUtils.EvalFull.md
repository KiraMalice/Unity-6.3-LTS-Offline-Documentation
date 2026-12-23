---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.EvalFull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.EvalFull.html"
source_sha256: d6c9ed71a3a5894e3deb5de41589b1d65251e643d071a2641dd1ffda6e1f4695
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).EvalFull

## Declaration

```csharp
public static Vector2 EvalFull(Unity.VectorGraphics.BezierSegment segment,
float t,
out Vector2 tangent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The curve segment on which to evaluate the normal |
| t | The parametric location on the curve |
| tangent | The output tangent at parametric location "t" |

### Returns

**Vector2**
The position on the curve at parametric location "t"

### Description

Evalutes both the position and tangent on a curve segment.

This is more efficient than calling "Eval" and "EvalTangent" successively.

---

## Declaration

```csharp
public static Vector2 EvalFull(Unity.VectorGraphics.BezierSegment segment,
float t,
out Vector2 tangent,
out Vector2 normal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The curve segment on which to evaluate the normal |
| t | The parametric location on the curve |
| tangent | The output tangent at parametric location "t" |
| normal | The output normal at parametric location "t" |

### Returns

**Vector2**
The position on the curve at parametric location "t"

### Description

Evalutes the position, tangent and normal on a curve segment.

This is more efficient than calling "Eval", "EvalTangent" and "EvalNormal" successively.
