---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer-sortingFudge.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer-sortingFudge.html"
source_sha256: 5ef8ffbe176561ebef3251709ca9c0567620478cab8a30f95c46073672ca288b
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).sortingFudge

## Declaration

```csharp
public float sortingFudge;
```

### Description

Biases Particle System sorting amongst other transparencies.

Use lower (negative) numbers to prioritize the Particle System to draw closer to the front, and use higher numbers to prioritize other transparent objects.
