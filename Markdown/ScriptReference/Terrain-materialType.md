---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-materialType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-materialType.html"
source_sha256: ee28f6a1514163eebe3cbada03716b18d8a1601b18cd2922098e4460d3c1a338
---

**Method group is Obsolete**

# [Terrain](Terrain.md).materialType

## Declaration

```csharp
Obsolete 

public MaterialType materialType;
```

### Description

The type of the material used to render the terrain. Could be one of the built-in types or custom. See Terrain.MaterialType.

If you want to use a custom material, set this to Terrain.MaterialType.Custom, then assign a material to [Terrain.materialTemplate](Terrain-materialTemplate.md). Terrain.MaterialType.Custom with [Terrain.materialTemplate](Terrain-materialTemplate.md) == null is identical to Terrain.MaterialType.BuiltInLegacyDiffuse.
