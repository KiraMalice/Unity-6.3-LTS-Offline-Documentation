---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.html"
source_sha256: 96177042fd816aba44df8d64a2451711cd19bb958e0025b7b1adc1031b1cca98
---

# NavMesh

class in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

Singleton class to access the baked NavMesh.

Use the NavMesh class to perform spatial queries such as pathfinding and walkability tests. This class also lets you set the pathfinding cost for specific area types, and tweak the global behavior of pathfinding and avoidance.  
  
Before you can use spatial queries, you must first bake the NavMesh to your scene.  
  
See also:  
• [Create a NavMesh](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/CreateNavMesh.html) – for more information on how to setup and bake NavMesh  
• [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html) – to learn how to use different Area types.  
• [NavMeshAgent](AI.NavMeshAgent.md) – to learn how to control and move NavMesh Agents.  
• [NavMeshObstacle](AI.NavMeshObstacle.md) – to learn how to control NavMesh Obstacles using scripting.  
• [NavMeshLink](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshLink.html) – to learn how to control Off-Mesh Links using scripting.

### Static Properties

| Property | Description |
| --- | --- |
| [AllAreas](AI.NavMesh.AllAreas.md) | Area mask constant that includes all NavMesh areas. |
| [avoidancePredictionTime](AI.NavMesh-avoidancePredictionTime.md) | Describes how far in the future the agents predict collisions for avoidance. |
| [onPreUpdate](AI.NavMesh-onPreUpdate.md) | Set a function to be called before the NavMesh is updated during the frame update execution. |
| [pathfindingIterationsPerFrame](AI.NavMesh-pathfindingIterationsPerFrame.md) | The maximum number of nodes processed for each frame during the asynchronous pathfinding process. |

### Static Methods

| Method | Description |
| --- | --- |
| [AddLink](AI.NavMesh.AddLink.md) | Adds a link to the NavMesh. The link is described by the NavMeshLinkData struct. |
| [AddNavMeshData](AI.NavMesh.AddNavMeshData.md) | Adds the specified NavMeshData to the game. |
| [CalculatePath](AI.NavMesh.CalculatePath.md) | Calculate a path between two points and store the resulting path. |
| [CalculateTriangulation](AI.NavMesh.CalculateTriangulation.md) | Calculates a triangulation of all the NavMeshes that are present in the scene at the time of the call. |
| [CreateSettings](AI.NavMesh.CreateSettings.md) | Creates and returns a new entry of NavMesh build settings available for runtime NavMesh building. |
| [FindClosestEdge](AI.NavMesh.FindClosestEdge.md) | Locate the closest NavMesh edge from a point on the NavMesh. |
| [GetAreaCost](AI.NavMesh.GetAreaCost.md) | Gets the cost for path finding over geometry of the area type. |
| [GetAreaFromName](AI.NavMesh.GetAreaFromName.md) | Returns the area index for a named NavMesh area type. |
| [GetAreaNames](AI.NavMesh.GetAreaNames.md) | Get all the NavMesh area names. |
| [GetLinkOwner](AI.NavMesh.GetLinkOwner.md) | Gets the object, if any, that is associated with the link instance. |
| [GetSettingsByID](AI.NavMesh.GetSettingsByID.md) | Returns an existing entry of NavMesh build settings. |
| [GetSettingsByIndex](AI.NavMesh.GetSettingsByIndex.md) | Returns an existing entry of NavMesh build settings by its ordered index. |
| [GetSettingsCount](AI.NavMesh.GetSettingsCount.md) | Returns the number of registered NavMesh build settings. |
| [GetSettingsNameFromID](AI.NavMesh.GetSettingsNameFromID.md) | Returns the name associated with the NavMesh build settings matching the provided agent type ID. |
| [IsLinkActive](AI.NavMesh.IsLinkActive.md) | Determines whether the instance of the link can be used to calculate paths, and if NavMesh agents can move over it. |
| [IsLinkOccupied](AI.NavMesh.IsLinkOccupied.md) | Determines whether or not a NavMesh agent is currently using this link. |
| [IsLinkValid](AI.NavMesh.IsLinkValid.md) | Determines whether the link instance is part of the current data used for navigation. |
| [Raycast](AI.NavMesh.Raycast.md) | Trace a line between two points on the NavMesh. |
| [RemoveAllNavMeshData](AI.NavMesh.RemoveAllNavMeshData.md) | Removes all NavMesh surfaces and links from the game. |
| [RemoveLink](AI.NavMesh.RemoveLink.md) | Removes a link from the NavMesh. |
| [RemoveNavMeshData](AI.NavMesh.RemoveNavMeshData.md) | Removes the specified NavMeshDataInstance from the game, making it unavailable for agents and queries. |
| [RemoveSettings](AI.NavMesh.RemoveSettings.md) | Removes the build settings matching the agent type ID. |
| [SamplePosition](AI.NavMesh.SamplePosition.md) | Finds the nearest point based on the NavMesh within a specified range. |
| [SetAreaCost](AI.NavMesh.SetAreaCost.md) | Sets the cost for finding path over geometry of the area type on all agents. |
| [SetLinkActive](AI.NavMesh.SetLinkActive.md) | Activates or deactivates the link instance. An active link instance can be traversed by agents and used to plan paths, but a deactivated link cannot. |
| [SetLinkOwner](AI.NavMesh.SetLinkOwner.md) | Associates an object with the instance of a link. |

### Delegates

| Delegate | Description |
| --- | --- |
| [OnNavMeshPreUpdate](AI.NavMesh.OnNavMeshPreUpdate.md) | Registers callback methods to be invoked before the NavMesh system updates. |
