---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.GetSettingsByID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.GetSettingsByID.html"
source_sha256: d61083f234bfa3e6db00441fb96e74c6ea04ac48249f6f50b055329e517ea858
---

# [NavMesh](AI.NavMesh.md).GetSettingsByID

## Declaration

```csharp
public static AI.NavMeshBuildSettings GetSettingsByID(int agentTypeID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| agentTypeID | The ID to look for. |

### Returns

**NavMeshBuildSettings**
The settings found.

### Description

Returns an existing entry of NavMesh build settings.

If no previously-created settings match the provided agent type ID, the returned [NavMeshBuildSettings](AI.NavMeshBuildSettings.md) struct will have the agentTypeID set to -1. See also: [NavMeshBuildSettings](AI.NavMeshBuildSettings.md).  
  
**Note:** A default entry will always exist for the agentTypeID being 0.
