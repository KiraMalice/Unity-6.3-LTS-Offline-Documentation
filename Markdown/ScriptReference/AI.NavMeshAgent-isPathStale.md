---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-isPathStale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-isPathStale.html"
source_sha256: 5c60dcfa7974c25c82c14df89b8f6a59219241480e8665fa0099422d180a7cbb
---

# [NavMeshAgent](AI.NavMeshAgent.md).isPathStale

## Declaration

```csharp
public bool isPathStale;
```

### Description

Is the current path stale. (Read Only)

When true, the path may no longer be valid or optimal.
This flag will be set if: there are any changes to the [areaMask](AI.NavMeshAgent-areaMask.md), if any OffMeshLink is enabled or disabled, or if the costs for the NavMeshAreas have been changed.
