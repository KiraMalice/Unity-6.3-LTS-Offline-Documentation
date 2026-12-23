---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-updateUpAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-updateUpAxis.html"
source_sha256: fb5ac11e6ef5779f1ee06a829d1e870f6fbfae4926a974c0dbafa834643d1440
---

# [NavMeshAgent](AI.NavMeshAgent.md).updateUpAxis

## Declaration

```csharp
public bool updateUpAxis;
```

### Description

Allows you to specify whether the agent should be aligned to the up-axis of the NavMesh or link that it is placed on.

When this value is set to true, the agent will always be aligned to the local up-axis of the NavMesh or link that it is currently on. When set to false, the agent’s orientation is unaffected by the orientation of the NavMesh.
