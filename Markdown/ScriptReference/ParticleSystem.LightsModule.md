---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.LightsModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.LightsModule.html"
source_sha256: 337885de7fec5dda11ebe07191bb9a3a25cf4468d81255ce7a6c9f51a62e759f
---

# LightsModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Access the ParticleSystem Lights Module.

This module allows you to attach real-time Lights to a percentage of your particles.  
  
The Lights Module is a simple and powerful module that allows particles to cast light onto their environment easily. Lights can inherit properties from the particles they are attached to, such as color and size. Point and Spot Lights are supported, including shadow casting and Light cookies.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    public Light myLight;

    void Start()
    {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var lights = ps.lights;
        lights.enabled = true;
        lights.ratio = 0.5f;
        lights.light = myLight;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [alphaAffectsIntensity](ParticleSystem.LightsModule-alphaAffectsIntensity.md) | Toggle whether the system multiplies the particle alpha by the light intensity when it computes the final light intensity. |
| [enabled](ParticleSystem.LightsModule-enabled.md) | Specifies whether the LightsModule is enabled or disabled. |
| [intensity](ParticleSystem.LightsModule-intensity.md) | Define a curve to apply custom intensity scaling to particle Lights. |
| [intensityMultiplier](ParticleSystem.LightsModule-intensityMultiplier.md) | Intensity multiplier. |
| [light](ParticleSystem.LightsModule-light.md) | Select what Light Prefab you want to base your particle lights on. |
| [maxLights](ParticleSystem.LightsModule-maxLights.md) | Set a limit on how many Lights this Module can create. |
| [range](ParticleSystem.LightsModule-range.md) | Define a curve to apply custom range scaling to particle Lights. |
| [rangeMultiplier](ParticleSystem.LightsModule-rangeMultiplier.md) | Range multiplier. |
| [ratio](ParticleSystem.LightsModule-ratio.md) | Choose what proportion of particles receive a dynamic light. |
| [sizeAffectsRange](ParticleSystem.LightsModule-sizeAffectsRange.md) | Toggle whether the system multiplies the particle size by the light range to determine the final light range. |
| [useParticleColor](ParticleSystem.LightsModule-useParticleColor.md) | Toggle whether the particle lights multiply their color by the particle color. |
| [useRandomDistribution](ParticleSystem.LightsModule-useRandomDistribution.md) | Randomly assign Lights to new particles based on ParticleSystem.LightsModule.ratio. |
