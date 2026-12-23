---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MinMaxCurve.Evaluate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MinMaxCurve.Evaluate.html"
source_sha256: 2955b85dce8fb0dabc8671565d41d7efc01b6a5eb91a12219f6a6a78fac463ef
---

# [ParticleSystem.MinMaxCurve](ParticleSystem.MinMaxCurve.md).Evaluate

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float Evaluate(float time);
```

## Declaration

```csharp
public float Evaluate(float time,
float lerpFactor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | Normalized time (in the range 0 - 1, where 1 represents 100%) at which to evaluate the curve. This is valid when [ParticleSystem.MinMaxCurve.mode](ParticleSystem.MinMaxCurve-mode.md) is set to [ParticleSystemCurveMode.Curve](ParticleSystemCurveMode.Curve.md) or [ParticleSystemCurveMode.TwoCurves](ParticleSystemCurveMode.TwoCurves.md). |
| lerpFactor | Blend between the two curves/constants (Valid when [ParticleSystem.MinMaxCurve.mode](ParticleSystem.MinMaxCurve-mode.md) is set to [ParticleSystemCurveMode.TwoConstants](ParticleSystemCurveMode.TwoConstants.md) or [ParticleSystemCurveMode.TwoCurves](ParticleSystemCurveMode.TwoCurves.md)). |

### Returns

**float**
Calculated curve/constant value.

### Description

Manually query the curve to calculate values based on what mode it is in.

This automatically clamps the time and lerpFactor properties between 0 and 1.
