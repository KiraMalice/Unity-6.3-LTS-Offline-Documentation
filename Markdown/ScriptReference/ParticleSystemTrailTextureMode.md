---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemTrailTextureMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemTrailTextureMode.html"
source_sha256: 6342e81494a1f6dcf97941135816f37cd9ea5632bb6fa4b8aeaea053d3a5c679
---

# ParticleSystemTrailTextureMode

enumeration

## Declaration

```csharp

```

### Description

Choose how textures are applied to Particle Trails.

### Properties

| Property | Description |
| --- | --- |
| [Stretch](ParticleSystemTrailTextureMode.Stretch.md) | Map the texture once along the entire length of the trail. |
| [Tile](ParticleSystemTrailTextureMode.Tile.md) | Repeat the texture along the trail. To set the tiling rate, use Material.SetTextureScale. |
| [DistributePerSegment](ParticleSystemTrailTextureMode.DistributePerSegment.md) | Map the texture once along the entire length of the trail, assuming all vertices are evenly spaced. |
| [RepeatPerSegment](ParticleSystemTrailTextureMode.RepeatPerSegment.md) | Repeat the texture along the trail, repeating at a rate of once per trail segment. To adjust the tiling rate, use Material.SetTextureScale. |
| [Static](ParticleSystemTrailTextureMode.Static.md) | Trails do not change the texture coordinates of existing points when they add or remove points. |
