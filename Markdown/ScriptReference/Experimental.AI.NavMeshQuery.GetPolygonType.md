---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.GetPolygonType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.GetPolygonType.html"
source_sha256: 54f36760e674c7268c2b7ccd9aedabe468ac3f52ae7a8d8d4acec27f6bc072dc
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).GetPolygonType

## Declaration

```csharp
Obsolete 


public NavMeshPolyTypes GetPolygonType(PolygonId polygon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| polygon | Identifier of a node from a NavMesh surface or link. |

### Returns

**NavMeshPolyTypes**
`Ground` when the node is a polygon on a NavMesh surface.  
`OffMeshConnection` when the node is a [NavMeshLink](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshLink.html) or an AI.OffMeshLink.

### Description

Returns whether the NavMesh node is a polygon or a link.

The type can be determined even after the specified node has become invalid in the query's NavMeshWorld.  
  
**Known issue, to be fixed:** If the query's Experimental.AI.NavMeshWorld is invalid for any reason, the method returns Experimental.AI.NavMeshPolyTypes.OffMeshConnection.  
  
Additional resources: Experimental.AI.NavMeshPolyTypes, Experimental.AI.NavMeshQuery.IsValid, Experimental.AI.NavMeshWorld.IsValid.
