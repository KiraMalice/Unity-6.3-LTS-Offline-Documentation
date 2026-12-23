---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.SetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.SetPath.html"
source_sha256: 564dd7b47cd3290b12d5589d6736f738468acbd35d6b4c73a1b71f11741eb951
---

# [NavMeshAgent](AI.NavMeshAgent.md).SetPath

## Declaration

```csharp
public bool SetPath(AI.NavMeshPath path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | New path to follow. |

### Returns

**bool**
True if the path is succesfully assigned.

### Description

Assign a new path to this agent.

If the path is succesfully assigned the agent will resume movement toward the new target.
If the path cannot be assigned the path will be cleared (see [ResetPath](AI.NavMeshAgent.ResetPath.md)).
