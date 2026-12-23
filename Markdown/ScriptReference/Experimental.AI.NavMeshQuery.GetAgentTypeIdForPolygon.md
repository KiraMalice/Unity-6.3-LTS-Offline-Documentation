---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.GetAgentTypeIdForPolygon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.GetAgentTypeIdForPolygon.html"
source_sha256: 88c5d218b1dc67bb00b330763621540f4e463d0622faa682daa5517273f49179
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).GetAgentTypeIdForPolygon

## Declaration

```csharp
Obsolete 


public int GetAgentTypeIdForPolygon(PolygonId polygon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| polygon | Identifier of a node from a NavMesh surface or link. |

### Returns

**int**
Agent type identifier.

### Description

Returns the identifier of the agent type the NavMesh was baked for or for which the link has been configured.

When NavMesh surfaces are baked or links are configured the **Agent Type** allowed to use them needs to be specified. Each **Agent Type** is identified by a unique integer. Operations such as Experimental.AI.NavMeshQuery.MapLocation, [NavMesh.GetSettingsByID](AI.NavMesh.GetSettingsByID.md), [NavMesh.GetSettingsNameFromID](AI.NavMesh.GetSettingsNameFromID.md), [NavMeshBuilder.BuildNavMeshData](AI.NavMeshBuilder.BuildNavMeshData.md), and [NavMesh.CalculatePath](AI.NavMesh.CalculatePath.md) all require an agent type to be specified to distinguish between NavMeshes built for different agent configurations.
