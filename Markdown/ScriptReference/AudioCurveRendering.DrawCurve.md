---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioCurveRendering.DrawCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioCurveRendering.DrawCurve.html"
source_sha256: 6ecdd2e46bba6bc6e71a01b66f227d95ceca4b9015e6492148f0ca858311f534
---

# [AudioCurveRendering](AudioCurveRendering.md).DrawCurve

## Declaration

```csharp
public static void DrawCurve(Rect r,
AudioCurveRendering.AudioCurveEvaluator eval,
Color curveColor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | Rectangle determining the size of the graph. |
| eval | Curve evaluation function. |
| curveColor | Solid fill color of the curve. The alpha-channel determines the amount of opacity. |

### Description

Renders a thin curve determined by the curve evaluation function. The solid color of the curve is set by the curveColor argument.
