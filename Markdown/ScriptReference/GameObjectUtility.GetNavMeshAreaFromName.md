---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObjectUtility.GetNavMeshAreaFromName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObjectUtility.GetNavMeshAreaFromName.html"
source_sha256: f4190ec62c35049c07492610313821e176ff48db3858664077db8dd9849782d3
---

**Method group is Obsolete**

# [GameObjectUtility](GameObjectUtility.md).GetNavMeshAreaFromName

## Declaration

```csharp
Obsolete 


public static int GetNavMeshAreaFromName(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | NavMesh area name to query. |

### Returns

**int**
The NavMesh area index. If there is no NavMesh area with the requested name, the return value is -1.

### Description

Get the navmesh area index from the area name.
