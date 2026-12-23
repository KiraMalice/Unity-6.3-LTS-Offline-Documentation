---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-autoBraking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-autoBraking.html"
source_sha256: e92ec61015210eedda9cd3a4b8cb80319036a418a9a721f8379dd43317a5964b
---

# [NavMeshAgent](AI.NavMeshAgent.md).autoBraking

## Declaration

```csharp
public bool autoBraking;
```

### Description

Should the agent brake automatically to avoid overshooting the destination point?

If the agent needs to land close to the destination point then it will typically need to brake to avoid overshooting or endless "orbiting" around the target zone. If this property is set to true, the agent will brake automatically as it nears the destination.
