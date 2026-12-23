---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-preserveTilesOutsideBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-preserveTilesOutsideBounds.html"
source_sha256: d1c4689bd0ae426a93adc02079d3f3ea6043b5859b3f7b1a236404ece31e294c
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).preserveTilesOutsideBounds

## Declaration

```csharp
public bool preserveTilesOutsideBounds;
```

### Description

Specifies whether to keep the NavMesh unchanged in the sections outside the build bounds during a NavMesh update.

With this property enabled, a NavMesh update recomputes only the NavMesh tiles that fall completely inside the specified local bounds. All other tiles, such as those fully outside the bounds or those that only partially intersect them, remain unchanged. Unity rebuilds the recomputed tiles as usual from the provided [NavMeshBuildSource](AI.NavMeshBuildSource.md) objects.  
  
The default value is false, which means all tiles are rebuilt during a NavMesh update regardless of whether they fall inside the bounds.  
  
This property is useful when you need to update the NavMesh in a limited volume at runtime without affecting the rest of the NavMesh. Use this property to clear tiles in a specific area. Unity removes any tile inside the bounds that has no overlapping sources.  
  
The spatial dimensions of a NavMesh tile equal [tileSize](AI.NavMeshBuildSettings-tileSize.md) multiplied by [voxelSize](AI.NavMeshBuildSettings-voxelSize.md). The world position of the tile grid origin depends on the positions and rotations used to build and then to instantiate the [NavMeshData](AI.NavMeshData.md). The bounds passed to [NavMeshBuilder.UpdateNavMeshData](AI.NavMeshBuilder.UpdateNavMeshData.md) or [NavMeshBuilder.UpdateNavMeshDataAsync](AI.NavMeshBuilder.UpdateNavMeshDataAsync.md) are in local space relative to that origin.  
  
When this property is true, a NavMesh update has the following additional effects:

- Unity doesn't create the height mesh, and if one already exists, Unity removes it.
- Unity removes all automatically generated off-mesh links and doesn't regenerate them. This is because generated links cannot be modified for only one section of the NavMesh. Manually placed [NavMeshLink](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshLink.html) components are unaffected.
- The NavMesh builder carries over most build settings from the existing [NavMeshData](AI.NavMeshData.md) in order to preserve consistency. The exceptions are [minRegionArea](AI.NavMeshBuildSettings-minRegionArea.md), [maxJobWorkers](AI.NavMeshBuildSettings-maxJobWorkers.md), [debug](AI.NavMeshBuildSettings-debug.md), and [buildHeightMesh](AI.NavMeshBuildSettings-buildHeightMesh.md), which are taken from the settings you provide. Unity ignores changes to other settings such as [agentTypeID](AI.NavMeshBuildSettings-agentTypeID.md) or [agentHeight](AI.NavMeshBuildSettings-agentHeight.md). The values already stored in the [NavMeshData](AI.NavMeshData.md) are used instead.

Known issue: If you call [NavMeshBuilder.UpdateNavMeshDataAsync](AI.NavMeshBuilder.UpdateNavMeshDataAsync.md) a second time for the same [NavMeshData](AI.NavMeshData.md) object, the first operation is canceled. Therefore, you can't start operations with `preserveTilesOutsideBounds` in parallel to affect different parts of the NavMesh. Each call must wait for the previous operation's [AsyncOperation.isDone](AsyncOperation-isDone.md) to be true before starting.  
  
This property is available as of Unity 2020.1.
