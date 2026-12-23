---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-updatePosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-updatePosition.html"
source_sha256: 3c862060a4a7aa25f443e87d5b50c0b9d828fb3e115628f22972b38f7ee3c7d1
---

# [NavMeshAgent](AI.NavMeshAgent.md).updatePosition

## Declaration

```csharp
public bool updatePosition;
```

### Description

Gets or sets whether the transform position is synchronized with the simulated agent position. The default value is true.

When true: changing the transform position will affect the simulated position and vice-versa.  
  
When false: the simulated position will not be applied to the transform position and vice-versa.  
  
Setting [updatePosition](AI.NavMeshAgent-updatePosition.md) to false can be used to enable explicit control of the transform position via script.
This allows you to use the agent's simulated position to drive another component, which in turn sets the transform position (eg. animation with root motion or physics).  
  
When enabling the [updatePosition](AI.NavMeshAgent-updatePosition.md) (from previously being disabled), the transform will be moved to the simulated position. This way the agent stays constrained to the navmesh surface.
