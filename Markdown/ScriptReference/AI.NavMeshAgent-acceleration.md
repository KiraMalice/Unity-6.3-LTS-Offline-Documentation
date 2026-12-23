---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-acceleration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-acceleration.html"
source_sha256: dc824e08268d8d5ecd645df7ec04e915f89397ad2a79a4dc3aa884fdbb1016cd
---

# [NavMeshAgent](AI.NavMeshAgent.md).acceleration

## Declaration

```csharp
public float acceleration;
```

### Description

The maximum acceleration of an agent as it follows a path, given in units / sec^2.

An agent does not follow precisely the line segments of the path calculated by the navigation system but rather uses the waypoints along the path as intermediate destinations. This value is the maximum amount by which the agent can accelerate while moving towards the next waypoint.
