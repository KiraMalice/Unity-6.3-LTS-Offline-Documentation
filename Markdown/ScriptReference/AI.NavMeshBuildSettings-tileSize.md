---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-tileSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-tileSize.html"
source_sha256: 8f0acd81bb25289b54a32bc54cce298e4185c5cf1e83f9401a1bb6dc507872ce
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).tileSize

## Declaration

```csharp
public int tileSize;
```

### Description

Sets the tile size in voxel units.

The NavMesh is built in square tiles in order to build the mesh in parallel and to control maximum memory usage. It also helps to make the carving changes more local. If you plan to update NavMesh at runtime, a good tile size is around 32–128 voxels (roughly 5 to 20 meters for human size characters). 64 is good value to start, and you can use the [profiler window](../Manual/Profiler.md) to find a good trade off. Default value is 256, which is good for static baking. If you use a lot of [carving obstacles](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/CreateNavMeshObstacle.html) you can try a smaller size if you see in the profiler that a lot of time is being spent on carving.  
  
The tile size is specified in units of voxels per tile side length.  
  
Note: if you want to use this setting, you must also set [overrideTileSize](AI.NavMeshBuildSettings-overrideTileSize.md) to true.
