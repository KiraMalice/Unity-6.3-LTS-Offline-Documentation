---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioCurveRendering.AudioMinMaxCurveAndColorEvaluator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioCurveRendering.AudioMinMaxCurveAndColorEvaluator.html"
source_sha256: 1292adb68c880b49a66461093de223a9ae0639e27a9ed1dd4514c4c19188d04e
---

# [AudioCurveRendering](AudioCurveRendering.md).AudioMinMaxCurveAndColorEvaluator

## Declaration

```csharp
public delegate void AudioMinMaxCurveAndColorEvaluator(float x,
out Color col,
out float minValue,
out float maxValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | Normalized x-position in the range [0; 1] at which the min- and max-curves should be evaluated. |
| col | Color of the curve at the specified evaluation point. |
| minValue | Returned value of the minimum curve. Clamped to [-1; 1]. |
| maxValue | Returned value of the maximum curve. Clamped to [-1; 1]. |

### Description

Curve evaluation function that allows simultaneous evaluation of the min- and max-curves. The returned minValue and maxValue values are expected to be in the range [-1; 1] and a value of 0 corresponds to the vertical center of the rectangle that is drawn into. Values outside of this range will be clamped. Additionally the color of the curve at this point is evaluated.
