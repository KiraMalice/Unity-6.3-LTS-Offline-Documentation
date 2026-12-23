---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.AIModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.AIModule.html"
source_sha256: 42fc52eda58dd29547c821c8dddbd9a7d04075f1d7459887c050e074eb6da08a
---

# UnityEngine.AIModule

## Declaration

```csharp

```

### Description

The AI module implements the path finding features in Unity.

### Classes

| Class | Description |
| --- | --- |
| [NavMesh](AI.NavMesh.md) | Singleton class to access the baked NavMesh. |
| [NavMeshAgent](AI.NavMeshAgent.md) | Navigation mesh agent. |
| [NavMeshBuilder](AI.NavMeshBuilder.md) | Navigation mesh builder interface. |
| [NavMeshData](AI.NavMeshData.md) | Contains and represents NavMesh data. |
| [NavMeshObstacle](AI.NavMeshObstacle.md) | An obstacle for NavMeshAgents to avoid. |
| [NavMeshPath](AI.NavMeshPath.md) | A path as calculated by the navigation system. |

### Structs

| Struct | Description |
| --- | --- |
| [NavMeshBuildDebugSettings](AI.NavMeshBuildDebugSettings.md) | Specify which of the temporary data generated while building the NavMesh should be retained in memory after the process has completed. |
| [NavMeshBuildMarkup](AI.NavMeshBuildMarkup.md) | The NavMesh build markup allows you to control how certain objects are treated during the NavMesh build process, specifically when collecting sources for building. |
| [NavMeshBuildSettings](AI.NavMeshBuildSettings.md) | The NavMeshBuildSettings struct allows you to specify a collection of settings which describe the dimensions and limitations of a particular agent type. |
| [NavMeshBuildSource](AI.NavMeshBuildSource.md) | The input to the NavMesh builder is a list of NavMesh build sources. |
| [NavMeshDataInstance](AI.NavMeshDataInstance.md) | The instance is returned when adding NavMesh data. |
| [NavMeshHit](AI.NavMeshHit.md) | Information about a position that is the result of a query ran on the NavMesh. |
| [NavMeshLinkData](AI.NavMeshLinkData.md) | Used for runtime manipulation of links connecting polygons of the NavMesh. |
| [NavMeshLinkInstance](AI.NavMeshLinkInstance.md) | Represents a link available for pathfinding. |
| [NavMeshQueryFilter](AI.NavMeshQueryFilter.md) | Specifies which agent type and areas to consider when searching the NavMesh. |
| [NavMeshTriangulation](AI.NavMeshTriangulation.md) | Contains data describing a triangulation of a navmesh. |
| [OffMeshLinkData](AI.OffMeshLinkData.md) | State of OffMeshLink. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [NavMeshBuildDebugFlags](AI.NavMeshBuildDebugFlags.md) | Bitmask used for operating with debug data from the NavMesh build process. |
| [NavMeshBuildSourceShape](AI.NavMeshBuildSourceShape.md) | Used with NavMeshBuildSource to define the shape for building NavMesh. |
| [NavMeshCollectGeometry](AI.NavMeshCollectGeometry.md) | Used for specifying the type of geometry to collect. Used with NavMeshBuilder.CollectSources. |
| [NavMeshObstacleShape](AI.NavMeshObstacleShape.md) | Shape of the obstacle. |
| [NavMeshPathStatus](AI.NavMeshPathStatus.md) | Status of path. |
| [ObstacleAvoidanceType](AI.ObstacleAvoidanceType.md) | Level of obstacle avoidance. |
| [OffMeshLinkType](AI.OffMeshLinkType.md) | Link type specifier. |
