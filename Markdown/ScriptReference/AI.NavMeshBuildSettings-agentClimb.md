---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-agentClimb.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-agentClimb.html"
source_sha256: 3d195e490253284ed45dd871fd26f940e24959fa21715692373c71380da47ead
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).agentClimb

## Declaration

```csharp
public float agentClimb;
```

### Description

The maximum vertical step size an agent can take.

Must be less than agent height. This parameter is used to detect sharp discontinuities in the level (i.e. stairs, steps), and allow the agent to pass them.
