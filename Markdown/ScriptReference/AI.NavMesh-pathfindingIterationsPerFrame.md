---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh-pathfindingIterationsPerFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh-pathfindingIterationsPerFrame.html"
source_sha256: 52a6b21166172343657707807bfe2b29e9b8d95794a6a5d84be6f1848c6ae5ba
---

# [NavMesh](AI.NavMesh.md).pathfindingIterationsPerFrame

## Declaration

```csharp
public static int pathfindingIterationsPerFrame;
```

### Description

The maximum number of nodes processed for each frame during the asynchronous pathfinding process.

During the pathfinding process, the pathfinder expands only a certain number of nodes (NavMesh polygons) for each frame. This allows for smoother gameplay when processing long paths or when processing a large number of requests concurrently. However, the path request might take many frames to process.  
  
The iteration count only affects asynchronous pathfinding. This method of pathfinding is used when the NavMesh Agent destination is set with [NavMeshAgent.SetDestination](AI.NavMeshAgent.SetDestination.md) or [NavMeshAgent.destination](AI.NavMeshAgent-destination.md).  
  
Increasing this value causes faster path processing but it might also cause frame rate issues. The default value is 100. An ideal value is between 50 and 500.
