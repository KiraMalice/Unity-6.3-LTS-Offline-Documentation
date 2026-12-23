---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.PolygonLocalToWorldMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.PolygonLocalToWorldMatrix.html"
source_sha256: a386d8b9697b43f9255308293fa13592a4048c24302a0e87b9c87669d56e94cf
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).PolygonLocalToWorldMatrix

## Declaration

```csharp
Obsolete 


public Matrix4x4 PolygonLocalToWorldMatrix(PolygonId polygon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| polygon | NavMesh node for which its owner's transform must be determined. |

### Returns

**Matrix4x4**
Transformation matrix for the surface owning the specified polygon.  
[Matrix4x4.identity](Matrix4x4-identity.md) when the NavMesh node is a [NavMeshLink](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshLink.html) or an AI.OffMeshLink. Additional resources: Experimental.AI.NavMeshQuery.GetPolygonType.

### Description

Returns the transformation matrix of the NavMesh surface that contains the specified NavMesh node (Read Only).

[NavMeshData](AI.NavMeshData.md) surfaces have their transforms defined by the `position` and `rotation` values declared at the moment when they were baked with [NavMeshBuilder.BuildNavMeshData](AI.NavMeshBuilder.BuildNavMeshData.md), or as part of a [NavMeshSurface](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshSurface.html), or by explicitly setting the values for [NavMeshData.position](AI.NavMeshData-position.md) and [NavMeshData.rotation](AI.NavMeshData-rotation.md).  
  
Custom transforms for [NavMeshDataInstance](AI.NavMeshDataInstance.md)s can further be specified when they are created with explicit `position` and `rotation` values passed to the [NavMesh.AddNavMeshData](AI.NavMesh.AddNavMeshData.md)(data, position, rotation) method.  
  
**Important:** This method does not return the position and orientation of a single NavMesh polygon. It returns the position of the surface that owns the polygon.  
  
**Known issue:** Identity matrix is returned instead of the actual transform for NavMeshLinks that have been instantiated with a call to [NavMesh.AddLink](AI.NavMesh.AddLink.md)(link, position, rotation).  
  
Additional resources: Experimental.AI.NavMeshQuery.PolygonWorldToLocalMatrix.
