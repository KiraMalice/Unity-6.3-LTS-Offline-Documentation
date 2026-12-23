---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCurve.SmoothTangents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCurve.SmoothTangents.html"
source_sha256: 22ec96c995662aa782d9508e6ba9e3104a28cafafad8442b4a0d038418d44cb5
---

# [AnimationCurve](AnimationCurve.md).SmoothTangents

## Declaration

```csharp
public void SmoothTangents(int index,
float weight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the keyframe to be smoothed. |
| weight | The smoothing weight to apply to the keyframe's tangents. |

### Description

Smooth the in and out tangents of the keyframe at `index`.

A weight of 0 evens out tangents.
