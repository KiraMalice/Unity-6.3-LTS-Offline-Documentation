---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.VelocityOverLifetimeModule-radialMultiplier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.VelocityOverLifetimeModule-radialMultiplier.html"
source_sha256: c970a15d090177a788e47f7e446b1fc447dbd9fc4cbfcf0e3cc0b62ddab3bb29
---

# [ParticleSystem.VelocityOverLifetimeModule](ParticleSystem.VelocityOverLifetimeModule.md).radialMultiplier

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float radialMultiplier;
```

### Description

A multiplier for [ParticleSystem.VelocityOverLifetimeModule.radial](ParticleSystem.VelocityOverLifetimeModule-radial.md).

Changing this property is more efficient than accessing the entire curve, if you only want to change the overall speed multiplier.
