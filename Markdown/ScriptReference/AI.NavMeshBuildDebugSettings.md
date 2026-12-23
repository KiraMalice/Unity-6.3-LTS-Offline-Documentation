---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildDebugSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildDebugSettings.html"
source_sha256: 2359669f7b97473c9b8ca4eeac5febc952906491db72b5b0ff21aae58c88a3ff
---

# NavMeshBuildDebugSettings

struct in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

Specify which of the temporary data generated while building the NavMesh should be retained in memory after the process has completed.

It is possible to collect and display in the Editor the intermediate data used in the process of building the navigation mesh using the [NavMeshBuilder](AI.NavMeshBuilder.md). This can help with diagnosing those situations when the resulting NavMesh isn’t of the expected shape.  
  
![](../../StaticFiles/ScriptRefImages/NavMeshBuildDebug.png)  
*Input Geometry, Regions, Polygonal Mesh Detail and Raw Contours shown after building the NavMesh with debug options*  
  
The process for computing a NavMesh comprises of several sequential steps:  
i. decomposing the Scene's terrain and meshes into triangles;  
ii. rasterizing the input triangles into a 3D voxel representation and finding ledges;  
iii. partitioning the voxels lying at the surface into simpler horizontal regions;  
iv. finding a tight-fitting contour for each of these regions;  
v. simplifying the contours into polygonal shapes;  
vi. creating a mesh of convex polygons based on all the contours combined;  
vii. refining the polygonal mesh into a triangulated version that approximates better the Scene's original geometry.  
  
Through the use of the debug functionality the results from each stage can be captured and displayed separately, whereas normally they would get discarded when the NavMesh construction is completed.  
  
Depending on the Scene composition this debug data can be considerably large in size. It is stored in memory in a compressed manner but gets further expanded when being displayed.  
  
**Notes:**

1. Unity does not save Debug visualizations - they are only available during the session in which Unity is building the NavMesh.
2. Debug data is neither displayed nor collected when the system recomputes local patches of the NavMesh due to the presence of [NavMesh Obstacles](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/CreateNavMeshObstacle.html).

Additional resources: [NavMeshBuildSettings](AI.NavMeshBuildSettings.md), [NavMeshBuilder.BuildNavMeshData](AI.NavMeshBuilder.BuildNavMeshData.md), [NavMeshEditorHelpers.DrawBuildDebug](AI.NavMeshEditorHelpers.DrawBuildDebug.md).

### Properties

| Property | Description |
| --- | --- |
| [flags](AI.NavMeshBuildDebugSettings-flags.md) | Specify which types of debug data to collect when building the NavMesh. |
