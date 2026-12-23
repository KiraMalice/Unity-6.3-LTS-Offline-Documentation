---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/apply-forces-particles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/apply-forces-particles.html"
source_sha256: f4148f4a0b00d529cd7616ea7c1b8eae62bad3e50a12f7b51a418edcc005c21a
---

# Apply forces to particles

The **Particle System Force Field** component applies forces to particles in [Particle Systems](class-ParticleSystem.md).

To attach this component to a Particle System, enable the [External Forces Module](PartSysExtForceModule.md) in the Particle System, and assign either a Layer Mask, or the specific Force Field component.

Use the [Particle System Force Field](class-ParticleSystemForceField.md) component to apply various types of forces to particles.

All forces are applied in the local space of the Force Field. For example, rotating Transform affects the direction and rotation properties.

For a full introduction to particle systems and their uses, see documentation on [Particle Systems](ParticleSystems.md).
