---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule.html"
source_sha256: be3fc861e6ff063ae1d674409eacc731a3c85f9997040211b1de9976b2c91e30
---

# TrailModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the TrailsModule.

This module adds trails to your particles. For example, you can make the trails stay in the wake of particles as they move, or make them connect each particle in the system together.  
  
Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.trails](ParticleSystem-trails.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        ParticleSystem ps = GetComponent<ParticleSystem>();
        var trails = ps.trails;
        trails.enabled = true;
        trails.ratio = 0.5f;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [attachRibbonsToTransform](ParticleSystem.TrailModule-attachRibbonsToTransform.md) | Adds an extra position to each ribbon, connecting it to the location of the Transform Component. |
| [colorOverLifetime](ParticleSystem.TrailModule-colorOverLifetime.md) | The gradient that controls the trail colors during the lifetime of the attached particle. |
| [colorOverTrail](ParticleSystem.TrailModule-colorOverTrail.md) | The gradient that controls the trail colors over the length of the trail. |
| [dieWithParticles](ParticleSystem.TrailModule-dieWithParticles.md) | Specifies whether trails disappear immediately when their owning particle dies. When false, each trail persists until all its points have naturally expired, based on its lifetime. |
| [enabled](ParticleSystem.TrailModule-enabled.md) | Specifies whether the TrailModule is enabled or disabled. |
| [generateLightingData](ParticleSystem.TrailModule-generateLightingData.md) | Configures the trails to generate Normals and Tangents. With this data, Scene lighting can affect the trails via Normal Maps and the Unity Standard Shader, or your own custom-built Shaders. |
| [inheritParticleColor](ParticleSystem.TrailModule-inheritParticleColor.md) | Toggle whether the trail inherits the particle color as its starting color. |
| [lifetime](ParticleSystem.TrailModule-lifetime.md) | The curve describing the trail lifetime, throughout the lifetime of the particle. |
| [lifetimeMultiplier](ParticleSystem.TrailModule-lifetimeMultiplier.md) | A multiplier for ParticleSystem.TrailModule.lifetime. |
| [minVertexDistance](ParticleSystem.TrailModule-minVertexDistance.md) | Set the minimum distance each trail can travel before the system adds a new vertex to it. |
| [mode](ParticleSystem.TrailModule-mode.md) | Choose how the system generates the particle trails. |
| [ratio](ParticleSystem.TrailModule-ratio.md) | Choose what proportion of particles receive a trail. |
| [ribbonCount](ParticleSystem.TrailModule-ribbonCount.md) | Select how many lines to create through the Particle System. |
| [shadowBias](ParticleSystem.TrailModule-shadowBias.md) | Apply a shadow bias to prevent self-shadowing artifacts. The specified value is the proportion of the trail width at each segment. |
| [sizeAffectsLifetime](ParticleSystem.TrailModule-sizeAffectsLifetime.md) | Set whether the particle size acts as a multiplier on top of the trail lifetime. |
| [sizeAffectsWidth](ParticleSystem.TrailModule-sizeAffectsWidth.md) | Set whether the particle size acts as a multiplier on top of the trail width. |
| [splitSubEmitterRibbons](ParticleSystem.TrailModule-splitSubEmitterRibbons.md) | Specifies whether, if you use this system as a sub-emitter, ribbons connect particles from each parent particle independently. |
| [textureMode](ParticleSystem.TrailModule-textureMode.md) | Choose whether the U coordinate of the trail Texture is tiled or stretched. |
| [textureScale](ParticleSystem.TrailModule-textureScale.md) | A multiplier for the UV coordinates of the trail texture. |
| [widthOverTrail](ParticleSystem.TrailModule-widthOverTrail.md) | The curve describing the width of each trail point. |
| [widthOverTrailMultiplier](ParticleSystem.TrailModule-widthOverTrailMultiplier.md) | A multiplier for ParticleSystem.TrailModule.widthOverTrail. |
| [worldSpace](ParticleSystem.TrailModule-worldSpace.md) | Drop new trail points in world space, regardless of Particle System Simulation Space. |
