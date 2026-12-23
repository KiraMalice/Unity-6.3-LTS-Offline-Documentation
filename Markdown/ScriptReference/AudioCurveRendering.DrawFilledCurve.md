---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioCurveRendering.DrawFilledCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioCurveRendering.DrawFilledCurve.html"
source_sha256: 594e0553b9da939015832c7169a5226cef48a95b4d1fcdf5d50a24ffd3ce8e88
---

# [AudioCurveRendering](AudioCurveRendering.md).DrawFilledCurve

## Declaration

```csharp
public static void DrawFilledCurve(Rect r,
AudioCurveRendering.AudioCurveEvaluator eval,
Color curveColor);
```

## Declaration

```csharp
public static void DrawFilledCurve(Rect r,
AudioCurveRendering.AudioCurveAndColorEvaluator eval);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | Rectangle determining the size of the graph. |
| eval | Normalized x-position in the range [0; 1] at which the curve should be evaluated. The returned value is expected to be in the range [-1; 1] and a value of 0 corresponds to the vertical center of the rectangle that is drawn into. Values outside of this range will be clamped. |
| curveColor | Solid fill color of the curve. The alpha-channel determines the amount of opacity. |

### Description

Fills the area between the curve evaluated by the AudioCurveAndColorEvaluator provided and the bottom of the rectngle with smooth gradients along the edges.
