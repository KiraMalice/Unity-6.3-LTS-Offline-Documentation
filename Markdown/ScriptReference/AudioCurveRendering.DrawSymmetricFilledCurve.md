---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioCurveRendering.DrawSymmetricFilledCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioCurveRendering.DrawSymmetricFilledCurve.html"
source_sha256: e068f556cd0789bd83faeec3a1b7d0cc34037b08d190285a6834b6a7f3b18331
---

# [AudioCurveRendering](AudioCurveRendering.md).DrawSymmetricFilledCurve

## Declaration

```csharp
public static void DrawSymmetricFilledCurve(Rect r,
AudioCurveRendering.AudioCurveAndColorEvaluator eval);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | Rectangle determining the size of the graph. |
| eval | Normalized x-position in the range [0; 1] at which the curve should be evaluated. The returned value is expected to be in the range [0; 1] and a value of 0 corresponds to the vertical center of the rectangle that is drawn into. Values outside of this range will be clamped. |

### Description

Fills the area between the curve evaluated by the AudioCurveAndColorEvaluator provided and its vertical mirror image with smooth gradients along the edges. Useful for drawing amplitude plots of audio signals.
