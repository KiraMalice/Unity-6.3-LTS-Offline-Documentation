---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintTool_1.GetName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintTool_1.GetName.html"
source_sha256: a62da399e34134a0739b2052ffc775d0a52543a94339ee13c8b191a5e9609bd5
---

# [TerrainPaintTool<T0>](TerrainTools.TerrainPaintTool_1.md).GetName

## Declaration

```csharp
public string GetName();
```

### Returns

**string**
Tool name.

### Description

Retrieves the name of the custom terrain tool.

This function must be implemented. Unity calls this method to populate the terrain tool inspector.
To override a built-in tool with this one, you can provide the same name as the tool to override.  
  
 Additional resources: [TerrainPaintTool<T0>](TerrainTools.TerrainPaintTool_1.md).
