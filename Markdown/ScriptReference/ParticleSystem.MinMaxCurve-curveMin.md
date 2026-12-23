---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MinMaxCurve-curveMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MinMaxCurve-curveMin.html"
source_sha256: 4759d31fb326f96a47046224fe05f0a3a14f928e21ed9ab983894a53920f53d1
---

# [ParticleSystem.MinMaxCurve](ParticleSystem.MinMaxCurve.md).curveMin

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public AnimationCurve curveMin;
```

### Description

Set a curve for the lower bound.

You should set the values between 0 and 1. Use the curve multiplier to define the overall range of the curve.
Useful when [ParticleSystem.MinMaxCurve.mode](ParticleSystem.MinMaxCurve-mode.md) is set to [ParticleSystemCurveMode.TwoCurves](ParticleSystemCurveMode.TwoCurves.md).
Additional resources: ParticleSystem.MinMaxCurve.curveScalar.
