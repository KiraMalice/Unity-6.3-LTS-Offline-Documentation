---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.GetSettingsByIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.GetSettingsByIndex.html"
source_sha256: fb6a22bcec571c5fa234bc6ac3bc547ef1125db18f289182e0120a0279c4fb2a
---

# [NavMesh](AI.NavMesh.md).GetSettingsByIndex

## Declaration

```csharp
public static AI.NavMeshBuildSettings GetSettingsByIndex(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index to retrieve from. |

### Returns

**NavMeshBuildSettings**
The found settings.

### Description

Returns an existing entry of NavMesh build settings by its ordered index.

If the index is outside the valid range (0, GetSettingsCount-1), the returned NavMeshBuildSettings struct will have the agentTypeID set to -1.  
  
Additional resources: [NavMeshBuildSettings](AI.NavMeshBuildSettings.md) and [GetSettingsCount](AI.NavMesh.GetSettingsCount.md).
