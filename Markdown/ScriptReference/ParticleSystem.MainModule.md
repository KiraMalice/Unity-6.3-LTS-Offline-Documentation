---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule.html"
source_sha256: a7b7c28c191722013a0df6ee4daa6aabf1e5ec2d43e14ef15c9054f7af0484af
---

# MainModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the MainModule of a Particle System.

Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.main](ParticleSystem-main.md).

### Properties

| Property | Description |
| --- | --- |
| [cullingMode](ParticleSystem.MainModule-cullingMode.md) | Configure whether the Particle System will still be simulated each frame, when it is offscreen. |
| [customSimulationSpace](ParticleSystem.MainModule-customSimulationSpace.md) | Simulate particles relative to a custom transform component. |
| [duration](ParticleSystem.MainModule-duration.md) | The duration of the Particle System in seconds. |
| [emitterVelocity](ParticleSystem.MainModule-emitterVelocity.md) | The current Particle System velocity. |
| [emitterVelocityMode](ParticleSystem.MainModule-emitterVelocityMode.md) | Control how the Particle System calculates its velocity, when moving in the world. |
| [flipRotation](ParticleSystem.MainModule-flipRotation.md) | Makes some particles spin in the opposite direction. |
| [gravityModifier](ParticleSystem.MainModule-gravityModifier.md) | A scale that this Particle System applies to gravity, defined either by Physics.gravity or [Physics2D.gravity]]. |
| [gravityModifierMultiplier](ParticleSystem.MainModule-gravityModifierMultiplier.md) | Change the gravity multiplier. |
| [gravitySource](ParticleSystem.MainModule-gravitySource.md) | Specify whether to use the gravity strength from the 2D or 3D physics system. |
| [loop](ParticleSystem.MainModule-loop.md) | Specifies whether the Particle System is looping. |
| [maxParticles](ParticleSystem.MainModule-maxParticles.md) | The maximum number of particles to emit. |
| [playOnAwake](ParticleSystem.MainModule-playOnAwake.md) | If set to true, the Particle System automatically begins to play on startup. |
| [prewarm](ParticleSystem.MainModule-prewarm.md) | If ParticleSystem.MainModule.loop is true, when you enable this property, the Particle System looks like it has already simulated for one loop when first becoming visible. |
| [ringBufferLoopRange](ParticleSystem.MainModule-ringBufferLoopRange.md) | When ParticleSystem.MainModule.ringBufferMode is set to loop, this value defines the proportion of the particle life that loops. |
| [ringBufferMode](ParticleSystem.MainModule-ringBufferMode.md) | Configure the Particle System to not kill its particles when their lifetimes are exceeded. |
| [scalingMode](ParticleSystem.MainModule-scalingMode.md) | Control how the Particle System applies its Transform component to the particles it emits. |
| [simulationSpace](ParticleSystem.MainModule-simulationSpace.md) | This selects the space in which to simulate particles. It can be either world or local space. |
| [simulationSpeed](ParticleSystem.MainModule-simulationSpeed.md) | Override the default playback speed of the Particle System. |
| [startColor](ParticleSystem.MainModule-startColor.md) | The initial color of particles when the Particle System first spawns them. |
| [startDelay](ParticleSystem.MainModule-startDelay.md) | Start delay in seconds. |
| [startDelayMultiplier](ParticleSystem.MainModule-startDelayMultiplier.md) | A multiplier for ParticleSystem.MainModule.startDelay in seconds. |
| [startLifetime](ParticleSystem.MainModule-startLifetime.md) | The total lifetime in seconds that each new particle has. |
| [startLifetimeMultiplier](ParticleSystem.MainModule-startLifetimeMultiplier.md) | A multiplier for ParticleSystem.MainModule.startLifetime. |
| [startRotation](ParticleSystem.MainModule-startRotation.md) | The initial rotation of particles when the Particle System first spawns them. |
| [startRotation3D](ParticleSystem.MainModule-startRotation3D.md) | A flag to enable 3D particle rotation. |
| [startRotationMultiplier](ParticleSystem.MainModule-startRotationMultiplier.md) | A multiplier for ParticleSystem.MainModule.startRotation. |
| [startRotationX](ParticleSystem.MainModule-startRotationX.md) | The initial rotation of particles around the x-axis when emitted. |
| [startRotationXMultiplier](ParticleSystem.MainModule-startRotationXMultiplier.md) | The initial rotation multiplier of particles around the x-axis when the Particle System first spawns them. |
| [startRotationY](ParticleSystem.MainModule-startRotationY.md) | The initial rotation of particles around the y-axis when the Particle System first spawns them. |
| [startRotationYMultiplier](ParticleSystem.MainModule-startRotationYMultiplier.md) | The initial rotation multiplier of particles around the y-axis when the Particle System first spawns them.. |
| [startRotationZ](ParticleSystem.MainModule-startRotationZ.md) | The initial rotation of particles around the z-axis when the Particle System first spawns them |
| [startRotationZMultiplier](ParticleSystem.MainModule-startRotationZMultiplier.md) | The initial rotation multiplier of particles around the z-axis when the Particle System first spawns them. |
| [startSize](ParticleSystem.MainModule-startSize.md) | The initial size of particles when the Particle System first spawns them. |
| [startSize3D](ParticleSystem.MainModule-startSize3D.md) | A flag to enable specifying particle size individually for each axis. |
| [startSizeMultiplier](ParticleSystem.MainModule-startSizeMultiplier.md) | A multiplier for the initial size of particles when the Particle System first spawns them. |
| [startSizeX](ParticleSystem.MainModule-startSizeX.md) | The initial size of particles along the x-axis when the Particle System first spawns them. |
| [startSizeXMultiplier](ParticleSystem.MainModule-startSizeXMultiplier.md) | A multiplier for ParticleSystem.MainModule.startSizeX. |
| [startSizeY](ParticleSystem.MainModule-startSizeY.md) | The initial size of particles along the y-axis when the Particle System first spawns them. |
| [startSizeYMultiplier](ParticleSystem.MainModule-startSizeYMultiplier.md) | A multiplier for ParticleSystem.MainModule.startSizeY. |
| [startSizeZ](ParticleSystem.MainModule-startSizeZ.md) | The initial size of particles along the z-axis when the Particle System first spawns them. |
| [startSizeZMultiplier](ParticleSystem.MainModule-startSizeZMultiplier.md) | A multiplier for ParticleSystem.MainModule.startSizeZ. |
| [startSpeed](ParticleSystem.MainModule-startSpeed.md) | The initial speed of particles when the Particle System first spawns them. |
| [startSpeedMultiplier](ParticleSystem.MainModule-startSpeedMultiplier.md) | A multiplier for ParticleSystem.MainModule.startSpeed. |
| [stopAction](ParticleSystem.MainModule-stopAction.md) | Select whether to Disable or Destroy the GameObject, or to call the MonoBehaviour.OnParticleSystemStopped script Callback, when the Particle System stops and all particles have died. |
| [useUnscaledTime](ParticleSystem.MainModule-useUnscaledTime.md) | When true, use the unscaled delta time to simulate the Particle System. Otherwise, use the scaled delta time. |
