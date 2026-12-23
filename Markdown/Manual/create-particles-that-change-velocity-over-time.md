---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/create-particles-that-change-velocity-over-time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/create-particles-that-change-velocity-over-time.html"
source_sha256: 1978ade31a3a585da68fa558545af8a9c33188a9f3ff08c33e24c1ea1ca66e98
---

# Create particles that change velocity over time

To create particles that drift in a particular direction, use the [Velocity over Lifetime](PartSysVelOverLifeModule.md) module’s Linear X, Y and Z curves.

To create effects with particles that spin around a center position, use the use the [Velocity over Lifetime](PartSysVelOverLifeModule.md) module’s **Orbital** velocity values. Additionally, you can propel particles towards or away from a center position using the **Radial** velocity values. You can define a custom center of rotation for each particle by using the **Offset** value.

You can also use the [Velocity over Lifetime](PartSysVelOverLifeModule.md) module to adjust the speed of the particles in the Particle System without affecting their direction, by leaving all the above values at zero and only modifying the **Speed Modifier** value.
