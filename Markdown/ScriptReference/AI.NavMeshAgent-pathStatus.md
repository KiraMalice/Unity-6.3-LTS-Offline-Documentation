---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-pathStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-pathStatus.html"
source_sha256: b749144752c4eb089ed828e5be12cd2db6e70ef14f3056eaf1ad8d27f0dc779d
---

# [NavMeshAgent](AI.NavMeshAgent.md).pathStatus

## Declaration

```csharp
public AI.NavMeshPathStatus pathStatus;
```

### Description

The status of the current path (complete, partial or invalid).

Returns [NavMeshPathStatus.PathInvalid](AI.NavMeshPathStatus.PathInvalid.md) if either the path is invalid, or the agent is not yet initialized. (Additional resources: [NavMeshPath.status](AI.NavMeshPath-status.md).)
