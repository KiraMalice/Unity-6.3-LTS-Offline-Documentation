---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainInspectorUtility.TerrainShaderValidationGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainInspectorUtility.TerrainShaderValidationGUI.html"
source_sha256: 36b5dfcc379698b570aa721d39f1ed287ab6c10eba4fe96d30c83396270d5407
---

# [TerrainInspectorUtility](TerrainTools.TerrainInspectorUtility.md).TerrainShaderValidationGUI

## Declaration

```csharp
public static void TerrainShaderValidationGUI(Material material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | The Material to validate. |

### Description

Checks whether a Material is compatible with Terrain.

This method determines whether a Material is intended for Terrain use.
If the Material is incompatible with Terrain, Unity displays a warning message that lets you know where to find a shader that is compatible with Terrain. It also explains how you can use the `TerrainCompatible` tag to suppress this warning message.
