---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemCurveMode.TwoCurves.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemCurveMode.TwoCurves.html"
source_sha256: 9b70a6468424fe5a550782eefe531342b15e073566b8440a2cce2fd6fedf5b36
---

# [ParticleSystemCurveMode](ParticleSystemCurveMode.md).TwoCurves

## Declaration

```csharp

```

### Description

Use a random value between 2 curves for the [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

Two curves will each be evaluated at the input value (for example, Particle System age or particle speed, depending on the module), and a random value between the two results will be computed and returned. Thus, some control over the overall value is retained, but the result is still randomized.
