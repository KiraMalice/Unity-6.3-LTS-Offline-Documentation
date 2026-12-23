---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioCurveRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioCurveRendering.html"
source_sha256: 72e7bab327dedc10d3447085a1984f8b10f22acf7e56593b5f8b01dfb66232b3
---

# AudioCurveRendering

class in
UnityEditor

## Declaration

```csharp

```

### Description

Antialiased curve rendering functionality used by audio tools in the editor.

### Static Methods

| Method | Description |
| --- | --- |
| [DrawCurve](AudioCurveRendering.DrawCurve.md) | Renders a thin curve determined by the curve evaluation function. The solid color of the curve is set by the curveColor argument. |
| [DrawFilledCurve](AudioCurveRendering.DrawFilledCurve.md) | Fills the area between the curve evaluated by the AudioCurveAndColorEvaluator provided and the bottom of the rectngle with smooth gradients along the edges. |
| [DrawMinMaxFilledCurve](AudioCurveRendering.DrawMinMaxFilledCurve.md) | Fills the area between the two curves evaluated by the AudioMinMaxCurveAndColorEvaluator provided with smooth gradients along the edges. |
| [DrawSymmetricFilledCurve](AudioCurveRendering.DrawSymmetricFilledCurve.md) | Fills the area between the curve evaluated by the AudioCurveAndColorEvaluator provided and its vertical mirror image with smooth gradients along the edges. Useful for drawing amplitude plots of audio signals. |

### Delegates

| Delegate | Description |
| --- | --- |
| [AudioCurveAndColorEvaluator](AudioCurveRendering.AudioCurveAndColorEvaluator.md) | Curve evaluation function that allows simultaneous evaluation of the curve y-value and a color of the curve at that point. |
| [AudioCurveEvaluator](AudioCurveRendering.AudioCurveEvaluator.md) | Curve evaluation function used to evaluate the curve y-value and at the specified point. |
| [AudioMinMaxCurveAndColorEvaluator](AudioCurveRendering.AudioMinMaxCurveAndColorEvaluator.md) | Curve evaluation function that allows simultaneous evaluation of the min- and max-curves. The returned minValue and maxValue values are expected to be in the range [-1; 1] and a value of 0 corresponds to the vertical center of the rectangle that is drawn into. Values outside of this range will be clamped. Additionally the color of the curve at this point is evaluated. |
