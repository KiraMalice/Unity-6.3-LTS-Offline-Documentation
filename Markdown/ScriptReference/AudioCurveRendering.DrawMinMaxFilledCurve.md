---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioCurveRendering.DrawMinMaxFilledCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioCurveRendering.DrawMinMaxFilledCurve.html"
source_sha256: 9109fc2548dd4ef637556df4ebcb08a6bc0f76f8d522e7cd4d8af937e862d46e
---

# [AudioCurveRendering](AudioCurveRendering.md).DrawMinMaxFilledCurve

## Declaration

```csharp
public static void DrawMinMaxFilledCurve(Rect r,
AudioCurveRendering.AudioMinMaxCurveAndColorEvaluator eval);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | Rectangle determining the size of the graph. |
| eval | Normalized x-position in the range [0; 1] at which the min- and max-curves should be evaluated. The returned minValue and maxValue values are expected to be in the range [-1; 1] and a value of 0 corresponds to the vertical center of the rectangle that is drawn into. Values outside of this range will be clamped. |

### Description

Fills the area between the two curves evaluated by the AudioMinMaxCurveAndColorEvaluator provided with smooth gradients along the edges.
