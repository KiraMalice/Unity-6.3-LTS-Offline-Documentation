---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainChangedFlags.Holes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainChangedFlags.Holes.html"
source_sha256: 86a0694dd32beb2a39ef1cd12cf059abd8f8a125a63b996205c5d4c24424da73
---

# [TerrainChangedFlags](TerrainChangedFlags.md).Holes

## Declaration

```csharp

```

### Description

Indicates a change to the Terrain holes data.

This flag is set when there are changes to the Terrain holes data, for example, after calls to [TerrainData.SetHoles](TerrainData.SetHoles.md). Note that calls to [TerrainData.SetHolesDelayLOD](TerrainData.SetHolesDelayLOD.md) don't set this flag, even though those calls update the Terrain holes data. See [DelayedHolesUpdate](TerrainChangedFlags.DelayedHolesUpdate.md).
