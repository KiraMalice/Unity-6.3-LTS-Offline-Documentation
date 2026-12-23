---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemEmitterVelocityMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemEmitterVelocityMode.html"
source_sha256: 7f9b34a30219843d2b4c46daa8460a807b5ea9885bf039641a4f31f57738f82a
---

# ParticleSystemEmitterVelocityMode

enumeration

## Declaration

```csharp

```

### Description

Control how a Particle System calculates its velocity.

### Properties

| Property | Description |
| --- | --- |
| [Transform](ParticleSystemEmitterVelocityMode.Transform.md) | Calculate the Particle System velocity by using the Transform component. |
| [Rigidbody](ParticleSystemEmitterVelocityMode.Rigidbody.md) | Calculate the Particle System velocity by using a Rigidbody or Rigidbody2D component, if one exists on the GameObject. |
| [Custom](ParticleSystemEmitterVelocityMode.Custom.md) | When the Particle System calculates its velocity, it instead uses the custom value set in ParticleSystem.MainModule.emitterVelocity. |
