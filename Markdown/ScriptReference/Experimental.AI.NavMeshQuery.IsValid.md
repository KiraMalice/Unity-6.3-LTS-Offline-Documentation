---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.IsValid.html"
source_sha256: 126a1af0cab5843faa1b6b515114dcc53dc4cac33f7a813c153e19687a917cfb
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).IsValid

## Declaration

```csharp
Obsolete 


public bool IsValid(PolygonId polygon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| polygon | Identifier of the NavMesh node to be checked. |

### Description

Returns true if the node referenced by the specified Experimental.AI.PolygonId is active in the NavMesh.

You can make NavMesh nodes invalid when you remove the NavMesh surface or the links they belong to, or when you modify the NavMesh in their region, replacing them. You can remove the NavMesh surface and links with calls to [NavMesh.RemoveNavMeshData](AI.NavMesh.RemoveNavMeshData.md), [NavMesh.RemoveLink](AI.NavMesh.RemoveLink.md). To modify the NavMesh, call [NavMeshBuilder.UpdateNavMeshData](AI.NavMeshBuilder.UpdateNavMeshData.md) or use a [NavMeshObstacle](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshObstacle.html) to carve it.

---

## Declaration

```csharp
Obsolete 


public bool IsValid(NavMeshLocation location);
```

### Parameters

| Parameter | Description |
| --- | --- |
| location | Location on the NavMesh to be checked. Same as checking `location.polygon` directly. |

### Description

Returns `true` if the node referenced by the Experimental.AI.PolygonId contained in the Experimental.AI.NavMeshLocation is active in the NavMesh.
