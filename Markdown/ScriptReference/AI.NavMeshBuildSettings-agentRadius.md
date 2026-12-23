---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-agentRadius.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-agentRadius.html"
source_sha256: 88d508b88a56fa386814bbe606cc4bb27c6ef018449a3ce6f61c7e414fe4fec4
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).agentRadius

## Declaration

```csharp
public float agentRadius;
```

### Description

The radius of the agent for baking in world units.

The resulting NavMesh will be shrunk by this radius to make sure that agents do not clip to walls when close to obstacles, in some scenarios it can be useful to reduce this radius.
