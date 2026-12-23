---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-steeringTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-steeringTarget.html"
source_sha256: 09c633fdf4fe9dede76ad56dad8ca44209ae3053cce1a5316d6ecfed2b2c62e3
---

# [NavMeshAgent](AI.NavMeshAgent.md).steeringTarget

## Declaration

```csharp
public Vector3 steeringTarget;
```

### Description

Get the current steering target along the path. (Read Only)

This is typically the next corner along the path or the end point of the path.  
  
Unless the agent is moving on an OffMeshLink, there is a straight path between the agent and the steeringTarget.  
  
When approaching an OffMeshLink for traversal - the value is the position where the agent will enter the link.
While agent is traversing an OffMeshLink the value is the position where the agent will leave the link.
