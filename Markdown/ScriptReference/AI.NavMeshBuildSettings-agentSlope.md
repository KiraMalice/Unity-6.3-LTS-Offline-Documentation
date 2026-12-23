---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSettings-agentSlope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSettings-agentSlope.html"
source_sha256: 64b124d81ef4b0cd4c8cf2751eb5aa68395d946a661272a733d91beba5d981b3
---

# [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).agentSlope

## Declaration

```csharp
public float agentSlope;
```

### Description

The maximum slope angle which is walkable (angle in degrees).

The valid range is 0–60 degrees. Steep slopes will be excluded from the resulting NavMesh. Please note that setting the slope higher than 45 can give artifacts due to the voxelization process - i.e. a steep slope cannot be distinguished from a wall.
