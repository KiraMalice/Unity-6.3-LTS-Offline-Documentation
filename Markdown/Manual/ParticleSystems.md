---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/ParticleSystems.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/ParticleSystems.html"
source_sha256: 47af30b1ca37937ff0d142a134c27c99a99a0948cea3257e50555a802a767826
---

# Particle effects

A particle system simulates and renders many small images or Meshes, called particles, to produce a visual effect. Each particle in a system represents an individual graphical element in the effect. The system simulates every particle collectively to create the impression of the complete effect.

![The holo table in Unitys Spaceship demo. Made with the Visual Effect Graph.](../../uploads/Main/ParticleSystems-HoloTable.png)


The holo table in Unity’s Spaceship demo. Made with the Visual Effect Graph.

Particle systems are useful when you want to create dynamic objects like fire, smoke, or liquids because it is difficult to depict this kind of object with a Mesh (3D) or Sprite (2D). Meshes and Sprites are better at depicting solid objects such as a house or a car.

This section contains information on:

| **Topic** | **Description** |
| --- | --- |
| **[Choosing your particle system solution](ChoosingYourParticleSystem.md)** | Compare Unity’s particle systems: the Built-in Particle System and the Visual Effect Graph. |
| **[Create and view a Particle System](PartSysUsage.md)** | Add a Particle System component to a GameObject and preview it in the Scene view. |
| **[Vary Particle System properties over time](varying-particle-system-properties-over-time.md)** | Use constants and curves to animate numeric properties throughout a particle’s lifetime. |
| **[Configuring particles](configuring-particles.md)** | Configure emissions, global properties, movement, appearance, and physics. |
| **[Optimize the Particle System with the C# Job System](particle-system-job-system-integration.md)** | Apply custom behaviors across multiple threads using Unity’s C# Job System. |
| **[Access the Particle System from the Animation system](access-particle-system-from-animation.md)** | Use the Animator component to keyframe particle properties. |
| **[Particle System component reference](class-ParticleSystem.md)** | Reference for the base properties of the Particle System component. |
| **[Particle System component module reference](ParticleSystemModules.md)** | Reference for the property modules that define particle behavior and appearance. |

## Additional resources

- [Decals](visual-effects-decals.md)
- [Lens flares](visual-effects-lens-flares.md)
