---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemForceField-rotationRandomness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemForceField-rotationRandomness.html"
source_sha256: 9f430d0b93172923c47e023dcc3b19334d676b2e6cc51b1b7e4992b144fa226a
---

# [ParticleSystemForceField](ParticleSystemForceField.md).rotationRandomness

[Switch to Manual](../Manual/class-ParticleSystemForceField.md "Go to ParticleSystemForceField Component in the Manual")

## Declaration

```csharp
public Vector2 rotationRandomness;
```

### Description

Apply randomness to the Force Field axis that particles will travel around.

When applying rotational forces to particles, the particles will spin around the Z axis of the Force Field's Transform component by default.  
  
Using rotationRandomness allows each particle to deviate from this default axis by the specified amount. A value of 1 allows each particle to choose a completely random axis to spin around, whereas smaller values will constrain the movement more closely to the default axis.  
  
Additional resources: [ParticleSystemForceField](ParticleSystemForceField.md).
