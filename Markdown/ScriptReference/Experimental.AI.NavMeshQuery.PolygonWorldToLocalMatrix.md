---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.PolygonWorldToLocalMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.PolygonWorldToLocalMatrix.html"
source_sha256: ecb482cdb32d096692264220074a0e028a40ead80ac7d1a8ae6a2e4ce9e4bc44
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).PolygonWorldToLocalMatrix

## Declaration

```csharp
Obsolete 


public Matrix4x4 PolygonWorldToLocalMatrix(PolygonId polygon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| polygon | NavMesh node for which its owner's inverse transform must be determined. |

### Returns

**Matrix4x4**
Inverse transformation matrix of the surface owning the specified polygon.  
[Matrix4x4.identity](Matrix4x4-identity.md) when the NavMesh node is a [NavMeshLink](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshLink.html) or an AI.OffMeshLink. Additional resources: Experimental.AI.NavMeshQuery.GetPolygonType.

### Description

Returns the inverse transformation matrix of the NavMesh surface that contains the specified NavMesh node (Read Only).

In contrast to Experimental.AI.NavMeshQuery.PolygonLocalToWorldMatrix the returned matrix can be used for transforming a world-coordinates position into the local coordinate system of the NavMesh surface owning the specified polygon.  
  
**Important:** This method does not return the inverse position and orientation of a single NavMesh polygon. It returns the inverse position and orientation of the surface that owns the polygon.  
  
**Known issue:** Identity matrix is returned instead of the actual inverse transform for NavMeshLinks that have been instantiated with a call to [NavMesh.AddLink](AI.NavMesh.AddLink.md)(linkData, position, rotation).
