---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.ResetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.ResetPath.html"
source_sha256: bf8f5d040f12fdc9f67b33c45e2fbe9bb5ea14cca0379dd4dcb888e60d8456ba
---

# [NavMeshAgent](AI.NavMeshAgent.md).ResetPath

## Declaration

```csharp
public void ResetPath();
```

### Description

Clears the current path.

When the path is cleared, the agent will not start looking for a new path until SetDestination is called.  
  
Note that if the agent is on an OffMeshLink when this function is called, it will complete the link immediately.
