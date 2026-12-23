---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.NoiseModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.NoiseModule.html"
source_sha256: fb342742fb6220f9f502fe431b62de54d6e38293f00a84f285c1a6dccf3f8d50
---

# NoiseModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the NoiseModule.

The Noise Module allows you to apply turbulence to the movement of your particles. Use the low quality settings to create computationally efficient Noise, or simulate smoother, richer Noise with the higher quality settings. You can also choose to define the behavior of the Noise individually for each axis.  
  
Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.noise](ParticleSystem-noise.md).

### Properties

| Property | Description |
| --- | --- |
| [damping](ParticleSystem.NoiseModule-damping.md) | Higher frequency noise reduces the strength by a proportional amount, if enabled. |
| [enabled](ParticleSystem.NoiseModule-enabled.md) | Specifies whether the the NoiseModule is enabled or disabled. |
| [frequency](ParticleSystem.NoiseModule-frequency.md) | Low values create soft, smooth noise, and high values create rapidly changing noise. |
| [octaveCount](ParticleSystem.NoiseModule-octaveCount.md) | Layers of noise that combine to produce final noise. |
| [octaveMultiplier](ParticleSystem.NoiseModule-octaveMultiplier.md) | When combining each octave, scale the intensity by this amount. |
| [octaveScale](ParticleSystem.NoiseModule-octaveScale.md) | When combining each octave, zoom in by this amount. |
| [positionAmount](ParticleSystem.NoiseModule-positionAmount.md) | How much the noise affects the particle positions. |
| [quality](ParticleSystem.NoiseModule-quality.md) | Generate 1D, 2D or 3D noise. |
| [remap](ParticleSystem.NoiseModule-remap.md) | Define how the noise values are remapped. |
| [remapEnabled](ParticleSystem.NoiseModule-remapEnabled.md) | Enable remapping of the final noise values, allowing for noise values to be translated into different values. |
| [remapMultiplier](ParticleSystem.NoiseModule-remapMultiplier.md) | Remap multiplier. |
| [remapX](ParticleSystem.NoiseModule-remapX.md) | Define how the noise values are remapped on the x-axis, when using the ParticleSystem.NoiseModule.separateAxes option. |
| [remapXMultiplier](ParticleSystem.NoiseModule-remapXMultiplier.md) | x-axis remap multiplier. |
| [remapY](ParticleSystem.NoiseModule-remapY.md) | Define how the noise values are remapped on the y-axis, when using the ParticleSystem.NoiseModule.separateAxes option. |
| [remapYMultiplier](ParticleSystem.NoiseModule-remapYMultiplier.md) | y-axis remap multiplier. |
| [remapZ](ParticleSystem.NoiseModule-remapZ.md) | Define how the noise values are remapped on the z-axis, when using the ParticleSystem.NoiseModule.separateAxes option. |
| [remapZMultiplier](ParticleSystem.NoiseModule-remapZMultiplier.md) | z-axis remap multiplier. |
| [rotationAmount](ParticleSystem.NoiseModule-rotationAmount.md) | How much the noise affects the particle rotation, in degrees per second. |
| [scrollSpeed](ParticleSystem.NoiseModule-scrollSpeed.md) | Scroll the noise map over the Particle System. |
| [scrollSpeedMultiplier](ParticleSystem.NoiseModule-scrollSpeedMultiplier.md) | Scroll speed multiplier. |
| [separateAxes](ParticleSystem.NoiseModule-separateAxes.md) | Control the noise separately for each axis. |
| [sizeAmount](ParticleSystem.NoiseModule-sizeAmount.md) | How much the noise affects the particle sizes, applied as a multiplier on the size of each particle. |
| [strength](ParticleSystem.NoiseModule-strength.md) | How strong the overall noise effect is. |
| [strengthMultiplier](ParticleSystem.NoiseModule-strengthMultiplier.md) | Strength multiplier. |
| [strengthX](ParticleSystem.NoiseModule-strengthX.md) | Define the strength of the effect on the x-axis, when using the ParticleSystem.NoiseModule.separateAxes option. |
| [strengthXMultiplier](ParticleSystem.NoiseModule-strengthXMultiplier.md) | x-axis strength multiplier. |
| [strengthY](ParticleSystem.NoiseModule-strengthY.md) | Define the strength of the effect on the y-axis, when using the ParticleSystem.NoiseModule.separateAxes option. |
| [strengthYMultiplier](ParticleSystem.NoiseModule-strengthYMultiplier.md) | y-axis strength multiplier. |
| [strengthZ](ParticleSystem.NoiseModule-strengthZ.md) | Define the strength of the effect on the z-axis, when using the ParticleSystem.NoiseModule.separateAxes option. |
| [strengthZMultiplier](ParticleSystem.NoiseModule-strengthZMultiplier.md) | z-axis strength multiplier. |
