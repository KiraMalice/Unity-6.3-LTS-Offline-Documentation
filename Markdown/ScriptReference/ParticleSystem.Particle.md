---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle.html"
source_sha256: 268578d69389c1e7afaec3494f5bea1c37689c09b9489ef402cd6a87efa04e05
---

# Particle

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for a Particle.

Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.GetParticles](ParticleSystem.GetParticles.md), [ParticleSystem.SetParticles](ParticleSystem.SetParticles.md).

### Properties

| Property | Description |
| --- | --- |
| [angularVelocity](ParticleSystem.Particle-angularVelocity.md) | The angular velocity of the particle. |
| [angularVelocity3D](ParticleSystem.Particle-angularVelocity3D.md) | The 3D angular velocity of the particle. |
| [animatedVelocity](ParticleSystem.Particle-animatedVelocity.md) | The animated velocity of the particle. |
| [axisOfRotation](ParticleSystem.Particle-axisOfRotation.md) | Mesh particles rotate around this axis. |
| [position](ParticleSystem.Particle-position.md) | The position of the particle. |
| [randomSeed](ParticleSystem.Particle-randomSeed.md) | The random seed of the particle. |
| [remainingLifetime](ParticleSystem.Particle-remainingLifetime.md) | The remaining lifetime of the particle. |
| [rotation](ParticleSystem.Particle-rotation.md) | The rotation of the particle. |
| [rotation3D](ParticleSystem.Particle-rotation3D.md) | The 3D rotation of the particle. |
| [startColor](ParticleSystem.Particle-startColor.md) | The initial color of the particle. The current color of the particle is calculated procedurally based on this value and the active color modules. |
| [startLifetime](ParticleSystem.Particle-startLifetime.md) | The starting lifetime of the particle. |
| [startSize](ParticleSystem.Particle-startSize.md) | The initial size of the particle. The current size of the particle is calculated procedurally based on this value and the active size modules. |
| [startSize3D](ParticleSystem.Particle-startSize3D.md) | The initial 3D size of the particle. The current size of the particle is calculated procedurally based on this value and the active size modules. |
| [totalVelocity](ParticleSystem.Particle-totalVelocity.md) | The total velocity of the particle. |
| [velocity](ParticleSystem.Particle-velocity.md) | The velocity of the particle, measured in units per second. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetCurrentColor](ParticleSystem.Particle.GetCurrentColor.md) | Calculate the current color of the particle by applying the relevant curves to its startColor property. |
| [GetCurrentSize](ParticleSystem.Particle.GetCurrentSize.md) | Calculate the current size of the particle by applying the relevant curves to its startSize property. |
| [GetCurrentSize3D](ParticleSystem.Particle.GetCurrentSize3D.md) | Calculate the current 3D size of the particle by applying the relevant curves to its startSize3D property. |
| [GetMeshIndex](ParticleSystem.Particle.GetMeshIndex.md) | Calculate the Mesh index of the particle, used for choosing which Mesh a particle is rendered with. |
| [SetMeshIndex](ParticleSystem.Particle.SetMeshIndex.md) | Sets the Mesh index of the particle, used for choosing which Mesh a particle is rendered with. |
