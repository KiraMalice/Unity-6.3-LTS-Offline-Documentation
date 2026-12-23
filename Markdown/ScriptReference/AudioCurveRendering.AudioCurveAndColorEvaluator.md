---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioCurveRendering.AudioCurveAndColorEvaluator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioCurveRendering.AudioCurveAndColorEvaluator.html"
source_sha256: 31465691860ac73b4c87e8e5482f2c67620472d655e7bd05ffe4f3aa0e2f94a5
---

# [AudioCurveRendering](AudioCurveRendering.md).AudioCurveAndColorEvaluator

## Declaration

```csharp
public delegate float AudioCurveAndColorEvaluator(float x,
out Color col);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | Normalized x-position in the range [0; 1] at which the curve should be evaluated. |
| col | Color of the curve at the evaluated point. |

### Description

Curve evaluation function that allows simultaneous evaluation of the curve y-value and a color of the curve at that point.
