---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-voxelSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-voxelSize.html"
source_sha256: 2b9924c5fc7b2761e9076f74a8d74ab2f2a52a239cc4c539c2e64c9f428c2060
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).voxelSize

## Declaration

```csharp
public float voxelSize;
```

### Description

Sets the voxel size in world length units.

The NavMesh is built by first voxelizing the Scene, and then figuring out walkable spaces from the voxelized representation of the Scene. The voxel size controls how closely the NavMesh fits the geometry of your Scene, and is defined in world units.  
  
If you require a more detail so that the NavMesh more closely fits your Scene’s geometry, you can reduce the voxel size. An increase in detail will also cause your game to consume more memory and take more time to calculate the NavMesh data. The scaling is roughly quadratic, so doubling the resolution will result in an approximate quadrupling of the build time.  
  
In general you should aim to have 4-6 voxels per character diameter. For example, if you have a Scene with characters that have a radius of 0.3, a good voxel size is 0.1. The default value is set to a third of the agentRadius.  
  
Note: If you want to use this setting, you must also set [overrideVoxelSize](AI.NavMeshBuildSettings-overrideVoxelSize.md) to true.
