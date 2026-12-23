---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MinMaxCurve-curveMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MinMaxCurve-curveMax.html"
source_sha256: ec21630dccfe9f53b0499e9cf493a244a6393d15aea1c6c159c4beaf8e8c2447
---

# [ParticleSystem.MinMaxCurve](ParticleSystem.MinMaxCurve.md).curveMax

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public AnimationCurve curveMax;
```

### Description

Set a curve for the upper bound.

You should set the values between 0 and 1. Use the curve multiplier to define the overall range of the curve.
Useful when [ParticleSystem.MinMaxCurve.mode](ParticleSystem.MinMaxCurve-mode.md) is set to [ParticleSystemCurveMode.TwoCurves](ParticleSystemCurveMode.TwoCurves.md).
Additional resources: ParticleSystem.MinMaxCurve.curveScalar.
