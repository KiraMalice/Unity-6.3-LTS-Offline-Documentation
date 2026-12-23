---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemMeshDistribution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemMeshDistribution.html"
source_sha256: 4b757155c0c32ba9664c5b75ad5a8f7d39b24ecce9d7edef639bd8baef40de07
---

# ParticleSystemMeshDistribution

enumeration

## Declaration

```csharp

```

### Description

Sets which method Unity uses to randomly assign Meshes to particles.

The [ParticleSystemRenderer](ParticleSystemRenderer.md) uses this to determine how often to randomly select each Mesh.

### Properties

| Property | Description |
| --- | --- |
| [UniformRandom](ParticleSystemMeshDistribution.UniformRandom.md) | Use a uniform random value to give each Mesh an equal chance to appear. |
| [NonUniformRandom](ParticleSystemMeshDistribution.NonUniformRandom.md) | Use per-Mesh weights to make some Meshes appear more often than others. A higher weight value increases the chance of choosing the associated Mesh. |
