---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.CalculateTriangulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.CalculateTriangulation.html"
source_sha256: 0d776eeb70f609984b6cc6d4f6bae47184dd1b1f81749687dd7e6c82e02e22de
---

# [NavMesh](AI.NavMesh.md).CalculateTriangulation

## Declaration

```csharp
public static AI.NavMeshTriangulation CalculateTriangulation();
```

### Returns

**NavMeshTriangulation**
Object that contains a list of vertices and a list of indices that describe the triangles of the active NavMeshes.

### Description

Calculates a triangulation of all the NavMeshes that are present in the scene at the time of the call.

Calculates and returns a simple triangulation of all the NavMeshes that are currently active. The resulting object contains vertices, triangle indices and NavMesh [area types](AI.NavMesh.GetAreaFromName.md). The triangles from each NavMesh instance are grouped together in the array. These triangle groups are further sorted in the array based on the [agent types](AI.NavMeshBuildSettings-agentTypeID.md) that their originating NavMeshes were built for.   
The triangulation captures the current shape of the NavMeshes, which can include temporary holes [carved](AI.NavMeshObstacle-carving.md) by NavMeshObstacles.  
  
  
The returned mesh contains only the triangles used for pathfinding. It does not contain the detail that is used to place the agents on the walkable surface. This is noticeable on locations with curved surfaces.  
  
Additional resources: [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html) to learn how to use different Area types.
