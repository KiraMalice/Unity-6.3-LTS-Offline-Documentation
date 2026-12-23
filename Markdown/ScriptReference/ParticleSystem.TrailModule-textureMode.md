---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TrailModule-textureMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TrailModule-textureMode.html"
source_sha256: 635b5408ab717074416453941c1072c71355e70ddffb535902673dd86dbbe1ef
---

# [ParticleSystem.TrailModule](ParticleSystem.TrailModule.md).textureMode

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemTrailTextureMode textureMode;
```

### Description

Choose whether the U coordinate of the trail Texture is tiled or stretched.

Stretching maps the texture along the trail with no repeats. Tiling maps the texture along the trail with repeats every world unit. To change the repeat rate, use [ParticleSystem.TrailModule.textureScale](ParticleSystem.TrailModule-textureScale.md) or [Material.SetTextureScale](Material.SetTextureScale.md).
