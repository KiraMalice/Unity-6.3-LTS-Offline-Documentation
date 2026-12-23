---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemSimulationSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemSimulationSpace.html"
source_sha256: 30bec4abe6df19880274f165732244105cac1906f6a88972f6d98042b5d205ae
---

# ParticleSystemSimulationSpace

enumeration

## Declaration

```csharp

```

### Description

Defines the coordinate space in which particles are simulated.

The simulation space determines how particles' positions are calculated relative to their environment.
This property controls whether particles are simulated in local space, world space, or relative to a custom transform. The space is defined by the `ParticleSystemSimulationSpace` enum.  
  
For custom space simulation, use [ParticleSystem.MainModule.customSimulationSpace](ParticleSystem.MainModule-customSimulationSpace.md) to assign a specific Transform as the reference.

```csharp
using UnityEngine;

public class ParticleSimulationExample : MonoBehaviour
{
    [SerializeField] private ParticleSystem particleSystem;
    [SerializeField] private Transform customTransform;

    void Start()
    {
        var mainModule = particleSystem.main;

        // Set the simulation space to Custom and assign a transform.
        mainModule.simulationSpace = ParticleSystemSimulationSpace.Custom;
        mainModule.customSimulationSpace = customTransform;
    }
}
```

Additional resources: [MainModule](ParticleSystem.MainModule.md).

### Properties

| Property | Description |
| --- | --- |
| [Local](ParticleSystemSimulationSpace.Local.md) | Simulate particles in local space. |
| [World](ParticleSystemSimulationSpace.World.md) | Simulate particles in world space. |
| [Custom](ParticleSystemSimulationSpace.Custom.md) | Simulate particles relative to a custom transform component, defined by ParticleSystem.MainModule.customSimulationSpace. |
