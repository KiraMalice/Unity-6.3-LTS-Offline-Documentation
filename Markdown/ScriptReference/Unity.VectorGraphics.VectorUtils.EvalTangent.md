---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.EvalTangent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.EvalTangent.html"
source_sha256: 29b92baa1b659500afe99312e970a4eed21aad1349cc7e7ccfd6c86f927fe286
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).EvalTangent

## Declaration

```csharp
public static Vector2 EvalTangent(Unity.VectorGraphics.BezierSegment segment,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The curve segment on which to evaluate the tangent |
| t | The parametric location on the curve |

### Returns

**Vector2**
The tangent of the curve at parametric location "t"

### Description

Evaluates the tangent on a curve segment.
