---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-speed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-speed.html"
source_sha256: 2a9022ac9ac15d2a12c231e398e728d1ef7dd0ee154e314196d0f4ffa1cfc0d9
---

# [NavMeshAgent](AI.NavMeshAgent.md).speed

## Declaration

```csharp
public float speed;
```

### Description

Maximum movement speed when following a path.

An agent will typically need to speed up and slow down as it follows a path (eg, it will slow down to make a tight turn). The speed is often limited by the length of a path segment and the time taken to accelerate and brake, but the speed will not exceed the value set by this property even on a long, straight path.  
  
Additional resources: desiredVelocity.
