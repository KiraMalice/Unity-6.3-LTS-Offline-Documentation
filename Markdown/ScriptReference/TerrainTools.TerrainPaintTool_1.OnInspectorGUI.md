---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintTool_1.OnInspectorGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintTool_1.OnInspectorGUI.html"
source_sha256: bb4107c18ae161cfeb017a34a8a4befc751f49d572f5aff57feb7b2b5f6cf503
---

# [TerrainPaintTool<T0>](TerrainTools.TerrainPaintTool_1.md).OnInspectorGUI

## Declaration

```csharp
public void OnInspectorGUI(Terrain terrain,
TerrainTools.IOnInspectorGUI editContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Active Terrain object. |
| editContext | Interface used to communicate between Editor and Paint tools. |

### Description

Custom terrain tool OnInspectorGUI callback.

Unity calls this method to run tool-specific inspector controls and behavior.
Additional resources: [Editor.OnInspectorGUI](Editor.OnInspectorGUI.md).
