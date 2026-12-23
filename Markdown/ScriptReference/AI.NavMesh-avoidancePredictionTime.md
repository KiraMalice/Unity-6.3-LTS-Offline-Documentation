---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh-avoidancePredictionTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh-avoidancePredictionTime.html"
source_sha256: 09a2ed1158b2d0e0056ccec20da95c27abb3229c1edb8f5e91fcc164cc382a24
---

# [NavMesh](AI.NavMesh.md).avoidancePredictionTime

## Declaration

```csharp
public static float avoidancePredictionTime;
```

### Description

Describes how far in the future the agents predict collisions for avoidance.

The larger the value, the earlier the agents will start to avoid each other if they are on collision course. The value is measured in seconds. Default value is 2.0, a good range for tuning is between 0.5 and 5.0.
