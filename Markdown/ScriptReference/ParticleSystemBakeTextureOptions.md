---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemBakeTextureOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemBakeTextureOptions.html"
source_sha256: 13a5c390a61ee349ea16778f7475a6674bb2d310fa08932952936b0817d77a0e
---

# ParticleSystemBakeTextureOptions

enumeration

## Declaration

```csharp

```

### Description

Configure how a Particle System is baked into a texture.

### Properties

| Property | Description |
| --- | --- |
| [BakeRotationAndScale](ParticleSystemBakeTextureOptions.BakeRotationAndScale.md) | Bake the Transform rotation and scale into the texture. |
| [BakePosition](ParticleSystemBakeTextureOptions.BakePosition.md) | Bake the Transform position into the texture. |
| [PerVertex](ParticleSystemBakeTextureOptions.PerVertex.md) | Bake each vertex of each particle (i.e. 4 vertices per billboard). |
| [PerParticle](ParticleSystemBakeTextureOptions.PerParticle.md) | Only bake each particle, instead of each vertex of each particle (i.e. 1 vertex per billboard). |
| [IncludeParticleIndices](ParticleSystemBakeTextureOptions.IncludeParticleIndices.md) | Instead of only baking triangle indices into the indices texture, bake a 2 channel index texture containing triangle indices and particle indices. |
| [Default](ParticleSystemBakeTextureOptions.Default.md) | The default baking options. |
