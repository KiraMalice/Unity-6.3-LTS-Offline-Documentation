---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Simulate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Simulate.html"
source_sha256: cd72b873b08ab1328285d02afe1b43cf41c07329691de7716273a1ac06abf31d
---

# [ParticleSystem](ParticleSystem.md).Simulate

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void Simulate(float t);
```

## Declaration

```csharp
public void Simulate(float t,
bool withChildren = true);
```

## Declaration

```csharp
public void Simulate(float t,
bool withChildren = true,
bool restart = true);
```

## Declaration

```csharp
public void Simulate(float t,
bool withChildren = true,
bool restart = true,
bool fixedTimeStep = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| t | Time period in seconds to advance the ParticleSystem simulation by. If `restart` is true, the ParticleSystem will be reset to 0 time, and then advanced by this value. If `restart` is false, the ParticleSystem simulation will be advanced in time from its current state by this value. |
| withChildren | Fast-forward all child Particle Systems as well. |
| restart | Restart and start from the beginning. |
| fixedTimeStep | Only update the system at fixed intervals, based on the value in "Fixed Time" in the Time options. |

### Description

Fast-forwards the Particle System by simulating particles over the given period of time, then pauses it.

Additional resources: [Play](ParticleSystem.Play.md), [Pause](ParticleSystem.Pause.md) functions.
