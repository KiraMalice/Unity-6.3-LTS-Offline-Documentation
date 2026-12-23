---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-angularSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-angularSpeed.html"
source_sha256: 9a0c09bda08188bc8b5ca4fa692ece9368d7a428419294dd9d718dfceb36a7bd
---

# [NavMeshAgent](AI.NavMeshAgent.md).angularSpeed

## Declaration

```csharp
public float angularSpeed;
```

### Description

Maximum turning speed in (deg/s) while following a path.

This is the maximum rate at which the agent can turn as it rounds the "corner" defined by a waypoint. The actual turning circle is also influenced by the speed of the agent on approach and also the maximum acceleration.  
  
Additional resources: acceleration, velocity.
