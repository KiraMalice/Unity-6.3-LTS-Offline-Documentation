---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/PartSysInheritVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/PartSysInheritVelocity.html"
source_sha256: e3613d72b1e3c8eaab45b085152a32b773b4d83c3462b436fb27606db9284c18
---

# Inherit Velocity module reference

Use this module on subemitters. Each particle in the parent system can spawn particles in the subemitter. This module reads the velocity from the parent particle and controls how the speed of the subemitter particles reacts to that velocity over time.

## Properties

For some properties in this section, you can use different modes to set their value. For information on the modes you can use, refer to [Vary Particle System properties over time](varying-particle-system-properties-over-time.md).

| **Property** | **Function** |
| --- | --- |
| **Mode** | Specifies how the emitter velocity is applied to particles |
| Current | The emitter’s current velocity will be applied to all particles on every frame. For example, if the emitter slows down, all particles will also slow down. |
| Initial | The emitter’s velocity will be applied once, when each particle is born. Any changes to the emitter’s velocity made after a particle is born will not affect that particle. |
| **Multiplier** | The proportion of the emitter’s velocity that the particle should inherit. |

## Additional resources

- [Particle velocity](particle-velocity.md)
- [Create particles that change velocity over time](create-particles-that-change-velocity-over-time.md)
