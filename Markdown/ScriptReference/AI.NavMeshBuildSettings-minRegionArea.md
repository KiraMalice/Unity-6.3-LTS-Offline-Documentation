---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-minRegionArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-minRegionArea.html"
source_sha256: 2a78f4c7d0e92f2a8a03097c42d69a5025d797c617d99dd314c8669ac7f0845d
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).minRegionArea

## Declaration

```csharp
public float minRegionArea;
```

### Description

The approximate minimum area of individual NavMesh regions.

This property allows you to cull away small non-connected NavMesh regions. NavMesh regions whose surface area is smaller than the specified value, will be removed.  
  
Note: some regions may not get removed. The NavMesh is built in parallel as a grid of tiles. If a region straddles a tile boundary, the region is not removed. The reason for this is that the region pruning happens at a stage in the build process where surrounding tiles are not available.
