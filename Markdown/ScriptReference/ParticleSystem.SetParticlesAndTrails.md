---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SetParticlesAndTrails.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SetParticlesAndTrails.html"
source_sha256: 8cd52a15c71dab99a3c2f622a45cf3347ef45179ea5556d9d369af1c3e153e90
---

# [ParticleSystem](ParticleSystem.md).SetParticlesAndTrails

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void SetParticlesAndTrails(out Particle[] particles,
ParticleSystem.Trails trailData);
```

## Declaration

```csharp
public void SetParticlesAndTrails(out Particle[] particles,
ParticleSystem.Trails trailData,
int size);
```

## Declaration

```csharp
public void SetParticlesAndTrails(out Particle[] particles,
ParticleSystem.Trails trailData,
int size,
int offset);
```

## Declaration

```csharp
public void SetParticlesAndTrails(out NativeArray<Particle> particles,
ParticleSystem.Trails trailData);
```

## Declaration

```csharp
public void SetParticlesAndTrails(out NativeArray<Particle> particles,
ParticleSystem.Trails trailData,
int size);
```

## Declaration

```csharp
public void SetParticlesAndTrails(out NativeArray<Particle> particles,
ParticleSystem.Trails trailData,
int size,
int offset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| particles | The input particle buffer, which represents the particle state to apply to particles in this Particle System. |
| trailData | The Trails to apply to the Particle System. |
| size | The number of elements in the particles array that Unity should write to the Particle System. |
| offset | The location in the particle array to start assigning particles. For example, set the value to 4 to assign particles starting with the 4th particle in the array. |

### Description

Sets the particles and the trails of this Particle System.

Similar to [ParticleSystem.SetParticles](ParticleSystem.SetParticles.md), if you set the lifetime of a particle to a negative value, Unity removes that particle from the particle system. To keep the particle alive until other trails finish, disable Die With Particles in the Trails module Inspector window.
Additional resources: [GetParticles](ParticleSystem.GetParticles.md), [SetParticles](ParticleSystem.SetParticles.md), [SetTrails](ParticleSystem.SetTrails.md).
