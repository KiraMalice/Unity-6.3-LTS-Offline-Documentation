---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioCurveRendering.AudioCurveEvaluator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioCurveRendering.AudioCurveEvaluator.html"
source_sha256: 22b9650dd7ae9f54f7318276bd552b1e6f85fa202a5f7aae37097130fe0d2b92
---

# [AudioCurveRendering](AudioCurveRendering.md).AudioCurveEvaluator

## Declaration

```csharp
public delegate float AudioCurveEvaluator(float x);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | Normalized x-position in the range [0; 1] at which the curve should be evaluated. |

### Description

Curve evaluation function used to evaluate the curve y-value and at the specified point.
