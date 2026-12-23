---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/PartSysForceOverLifeModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/PartSysForceOverLifeModule.html"
source_sha256: c3e82f473f5b598e6a5d7ed89832fb204a8d4f43443993fad2c3d7c49536fca6
---

# Force over Lifetime module reference

Particles can be accelerated by forces (such as wind or attraction) that are specified in this module.

## Properties

For some properties in this section, you can use different modes to set their value. For information on the modes you can use, refer to [Vary Particle System properties over time](varying-particle-system-properties-over-time.md).

| ***Property*** | ***Function*** |
| --- | --- |
| **X, Y, Z** | Force applied to each particle in the X, Y and Z axes. |
| **Space** | Selects whether the force is applied in local or world space. |
| **Randomize** | When using the Two Constants or Two Curves modes, this causes a new force direction to be chosen on each frame within the defined ranges. This causes more turbulent, erratic movement. |

## Additional resources

- [Particle physics forces](particle-physics-forces.md)
