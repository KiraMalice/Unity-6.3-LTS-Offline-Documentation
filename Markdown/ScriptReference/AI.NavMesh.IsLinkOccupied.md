---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.IsLinkOccupied.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.IsLinkOccupied.html"
source_sha256: c6f4b10bf19684ee28dc12db184d3dca5eeeb058b714468cda7a940c54d1dc53
---

# [NavMesh](AI.NavMesh.md).IsLinkOccupied

## Declaration

```csharp
public static bool IsLinkOccupied(AI.NavMeshLinkInstance handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The link instance whose state to query. |

### Returns

**bool**
True if an agent is currently traversing the link, otherwise false.

### Description

Determines whether or not a NavMesh agent is currently using this link.

Use this method to determine if your NavMesh agent can move onto the specified NavMesh link instance. Only one NavMesh agent can traverse a NavMesh link instance at any one time, so your agent can't move onto a NavMesh link instance that is already occupied. A NavMesh link instance is occupied when any NavMesh agent moves onto the link as part of the path the agent has calculated to the [destination](AI.NavMeshAgent-destination.md). When the agent moves off of the link, either automatically or through a call to [NavMeshAgent.CompleteOffMeshLink](AI.NavMeshAgent.CompleteOffMeshLink.md), the link instance is no longer occupied.  
  
This method is available as of 2023.2.  
  
Additional resources: [NavMeshAgent.isOnOffMeshLink](AI.NavMeshAgent-isOnOffMeshLink.md).
