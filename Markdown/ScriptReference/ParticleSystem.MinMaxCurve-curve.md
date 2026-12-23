---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MinMaxCurve-curve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MinMaxCurve-curve.html"
source_sha256: 54c9e0b17362c7adf25015c87a1569d86466a0351b71a76339b7a9f09c763ee5
---

# [ParticleSystem.MinMaxCurve](ParticleSystem.MinMaxCurve.md).curve

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public AnimationCurve curve;
```

### Description

Set the curve.

You should set the values between 0 and 1. Use the curve multiplier to define the overall range of the curve.
Useful when [ParticleSystem.MinMaxCurve.mode](ParticleSystem.MinMaxCurve-mode.md) is set to [ParticleSystemCurveMode.Curve](ParticleSystemCurveMode.Curve.md).
