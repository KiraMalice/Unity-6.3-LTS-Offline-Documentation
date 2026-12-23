---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings.html"
source_sha256: 9ca409a5810d5856eccfb53b84799e8880ab08b2a950d402c0893d351bcc5a2d
---

# NavMeshBuildSettings

struct in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

The NavMeshBuildSettings struct allows you to specify a collection of settings which describe the dimensions and limitations of a particular agent type.

You might want to define multiple NavMeshBuildSettings if your game involves characters with large differences in height, width or climbing ability.  
  
You can also use this struct to control the precision and granularity of the build process, by setting the voxel and tile sizes. Some of the values are coupled, meaning there are constraints on the values based on other values. For example, it’s not valid for [agentClimb](AI.NavMeshBuildSettings-agentClimb.md) to be larger than [agentHeight](AI.NavMeshBuildSettings-agentHeight.md).
To help diagnose violations of these rules, a special method [ValidationReport](AI.NavMeshBuildSettings.ValidationReport.md) can be evaluated.

### Properties

| Property | Description |
| --- | --- |
| [agentClimb](AI.NavMeshBuildSettings-agentClimb.md) | The maximum vertical step size an agent can take. |
| [agentHeight](AI.NavMeshBuildSettings-agentHeight.md) | The height of the agent for baking in world units. |
| [agentRadius](AI.NavMeshBuildSettings-agentRadius.md) | The radius of the agent for baking in world units. |
| [agentSlope](AI.NavMeshBuildSettings-agentSlope.md) | The maximum slope angle which is walkable (angle in degrees). |
| [agentTypeID](AI.NavMeshBuildSettings-agentTypeID.md) | The agent type ID the NavMesh will be baked for. |
| [buildHeightMesh](AI.NavMeshBuildSettings-buildHeightMesh.md) | Enables the creation of additional data needed to determine the height at any position on the NavMesh more accurately. |
| [debug](AI.NavMeshBuildSettings-debug.md) | Options for collecting debug data during the build process. |
| [ledgeDropHeight](AI.NavMeshBuildSettings-ledgeDropHeight.md) | Maximum agent drop height. |
| [maxJobWorkers](AI.NavMeshBuildSettings-maxJobWorkers.md) | The maximum number of worker threads that the build process can utilize when building a NavMesh with these settings. |
| [maxJumpAcrossDistance](AI.NavMeshBuildSettings-maxJumpAcrossDistance.md) | Maximum agent jump distance. |
| [minRegionArea](AI.NavMeshBuildSettings-minRegionArea.md) | The approximate minimum area of individual NavMesh regions. |
| [overrideTileSize](AI.NavMeshBuildSettings-overrideTileSize.md) | Enables overriding the default tile size. Additional resources: tileSize. |
| [overrideVoxelSize](AI.NavMeshBuildSettings-overrideVoxelSize.md) | Enables overriding the default voxel size. Additional resources: voxelSize. |
| [preserveTilesOutsideBounds](AI.NavMeshBuildSettings-preserveTilesOutsideBounds.md) | Specifies whether to keep the NavMesh unchanged in the sections outside the build bounds during a NavMesh update. |
| [tileSize](AI.NavMeshBuildSettings-tileSize.md) | Sets the tile size in voxel units. |
| [voxelSize](AI.NavMeshBuildSettings-voxelSize.md) | Sets the voxel size in world length units. |

### Public Methods

| Method | Description |
| --- | --- |
| [ValidationReport](AI.NavMeshBuildSettings.ValidationReport.md) | Validates the properties of NavMeshBuildSettings. |
