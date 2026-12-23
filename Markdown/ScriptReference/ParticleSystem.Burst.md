---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Burst.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Burst.html"
source_sha256: cbe17510ef556813ad4c703bcf4c4cb485efe69525688e3d535eb422b4bdd735
---

# Burst

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for a Burst.

A burst is a particle emission event, where a number of particles are all emitted at the same time.
Additional resources: [ParticleSystem.emission](ParticleSystem-emission.md), ParticleSystem.emissionModule.SetBursts, ParticleSystem.emissionModule.GetBursts.

### Properties

| Property | Description |
| --- | --- |
| [count](ParticleSystem.Burst-count.md) | Specify the number of particles to emit. |
| [cycleCount](ParticleSystem.Burst-cycleCount.md) | Specifies how many times the system should play the burst. Set this to 0 to make it play indefinitely. |
| [maxCount](ParticleSystem.Burst-maxCount.md) | The maximum number of particles to emit. |
| [minCount](ParticleSystem.Burst-minCount.md) | The minimum number of particles to emit. |
| [probability](ParticleSystem.Burst-probability.md) | The probability that the system triggers a burst. |
| [repeatInterval](ParticleSystem.Burst-repeatInterval.md) | How often to repeat the burst, in seconds. |
| [time](ParticleSystem.Burst-time.md) | The time that each burst occurs. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ParticleSystem.Burst](ParticleSystem.Burst-ctor.md) | Construct a new Burst with a time and count. |
