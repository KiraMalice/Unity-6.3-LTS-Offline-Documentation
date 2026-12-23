---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer-rotateWithStretchDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer-rotateWithStretchDirection.html"
source_sha256: 32707cafdc311395c005b8328a4f93e0a53e8e53f077f4e5ed848f4053fab230
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).rotateWithStretchDirection

## Declaration

```csharp
public bool rotateWithStretchDirection;
```

### Description

Rotate the particles based on the direction they are stretched in. This is added on top of other particle rotation.

This property only has effect when [freeformStretching](ParticleSystemRenderer-freeformStretching.md) is enabled. When [freeformStretching](ParticleSystemRenderer-freeformStretching.md) is disabled, particles are always rotated based on the direction they are stretched in, even if [rotateWithStretchDirection](ParticleSystemRenderer-rotateWithStretchDirection.md) is false.
