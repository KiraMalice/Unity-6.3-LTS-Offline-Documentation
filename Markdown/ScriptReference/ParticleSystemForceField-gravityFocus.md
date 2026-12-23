---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemForceField-gravityFocus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemForceField-gravityFocus.html"
source_sha256: e19839fb50528578c4dd012fc98d60f8254e0bc1885d91be2f1e118c3b8f7e0a
---

# [ParticleSystemForceField](ParticleSystemForceField.md).gravityFocus

[Switch to Manual](../Manual/class-ParticleSystemForceField.md "Go to ParticleSystemForceField Component in the Manual")

## Declaration

```csharp
public float gravityFocus;
```

### Description

When using the gravity force, set this value between 0 and 1 to control the focal point of the gravity effect.

Setting a value of 0 causes particles to be attracted to the center of the volume, whereas setting a value of 1 will result in particles being attracted to the outer edge of the shape. Setting a value in between 0 and 1 will move the focal point between the inner and outer extents of the volume.
Additional resources: [ParticleSystemForceField](ParticleSystemForceField.md).
