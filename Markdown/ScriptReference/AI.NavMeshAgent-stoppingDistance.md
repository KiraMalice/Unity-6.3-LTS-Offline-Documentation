---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-stoppingDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-stoppingDistance.html"
source_sha256: 13329bd4b75d47e190f0ba493ecd52802144cb760abaff84f1ab2b4cf39b3d7f
---

# [NavMeshAgent](AI.NavMeshAgent.md).stoppingDistance

## Declaration

```csharp
public float stoppingDistance;
```

### Description

Stop within this distance from the target position.

It is seldom possible to land *exactly* at the target point, so this property can be used to set an acceptable radius within which the agent should stop. A larger stopping distance will give the agent more room for manoeuvre at the end of the path and might avoid sudden braking, turning or other unconvincing AI behaviour.
