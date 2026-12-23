---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.GetTrails.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.GetTrails.html"
source_sha256: 8e334dd8a2ab773b51324c8e805dc538310e9d1d9399babb9ec0a7619503dc3e
---

# [ParticleSystem](ParticleSystem.md).GetTrails

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.Trails GetTrails();
```

### Returns

**Trails**
The variable to populate with the Trails that currently belong to the Particle System..

### Description

Returns all the data relating to the current internal state of the Particle System Trails.

If you want to restore the Particle System to its current state in the future, store the Trails this function returns along with [ParticleSystem.GetParticles](ParticleSystem.GetParticles.md) and [ParticleSystem.GetPlaybackState](ParticleSystem.GetPlaybackState.md).  
  
Additional resources: [Trails](ParticleSystem.Trails.md), [SetTrails](ParticleSystem.SetTrails.md), [GetPlaybackState](ParticleSystem.GetPlaybackState.md).

---

## Declaration

```csharp
public int GetTrails(ref ParticleSystem.Trails trailData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trailData | The current Trails belonging to the Particle System. |

### Returns

**int**
The number of trails.

### Description

If you want to restore the Particle System to its current state in the future, store the Trails this function returns along with [ParticleSystem.GetParticles](ParticleSystem.GetParticles.md) and [ParticleSystem.GetPlaybackState](ParticleSystem.GetPlaybackState.md).  
  
This method allows you to get the trail data without creating any garbage, if you presize the trail data.  
  
Additional resources: [Trails](ParticleSystem.Trails.md), [SetTrails](ParticleSystem.SetTrails.md), [GetPlaybackState](ParticleSystem.GetPlaybackState.md).
