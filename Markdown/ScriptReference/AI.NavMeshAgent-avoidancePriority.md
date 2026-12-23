---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-avoidancePriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-avoidancePriority.html"
source_sha256: 1e3a882e4c28343e882b0474dcf3e611b2e60d91a30288abc939772c1247f95c
---

# [NavMeshAgent](AI.NavMeshAgent.md).avoidancePriority

## Declaration

```csharp
public int avoidancePriority;
```

### Description

The avoidance priority level.

When the agent is performing avoidance, agents of lower priority are ignored.
The valid range is from 0 to 99 where:
Most important = 0. Least important = 99. Default = 50.
