---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.Eval.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.Eval.html"
source_sha256: 54e7bda29d8f1e65375a2b0fccf223a42a79cb76a994db1658ff54a1b6fc8392
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).Eval

## Declaration

```csharp
public static Vector2 Eval(Unity.VectorGraphics.BezierSegment segment,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The curve segment on which to evaluate the position |
| t | The parametric location on the curve |

### Returns

**Vector2**
The position on the curve at parametric location "t"

### Description

Evaluates the position on a curve segment.
