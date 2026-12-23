---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SetParticles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SetParticles.html"
source_sha256: 585d7914762960dc11662d0b6d298afbd45b97e4803eb6480e1fbe6942417410
---

# [ParticleSystem](ParticleSystem.md).SetParticles

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void SetParticles(out Particle[] particles);
```

## Declaration

```csharp
public void SetParticles(out Particle[] particles,
int size);
```

## Declaration

```csharp
public void SetParticles(out Particle[] particles,
int size,
int offset);
```

## Declaration

```csharp
public void SetParticles(out NativeArray<Particle> particles);
```

## Declaration

```csharp
public void SetParticles(out NativeArray<Particle> particles,
int size);
```

## Declaration

```csharp
public void SetParticles(out NativeArray<Particle> particles,
int size,
int offset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| particles | The input particle buffer, which represents the particle state to apply to particles in this Particle System. |
| size | The number of elements in the particles array that Unity should write to the Particle System. |
| offset | The location in the particle array to start assigning particles. For example, set the value to 4 to assign particles starting with the 4th particle in the array. |

### Description

Sets the particles of this Particle System.

Setting the lifetime of a particle to a negative value will result in that particle being removed from the Particle System.
Additional resources: [GetParticles](ParticleSystem.GetParticles.md).
