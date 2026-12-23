---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.ToolManager.IsActiveTool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.ToolManager.IsActiveTool.html"
source_sha256: 8a57119399999885130b5c7959646ddf9564a996a7b043852ae0f84fb4c6f95b
---

# [ToolManager](EditorTools.ToolManager.md).IsActiveTool

## Declaration

```csharp
public static bool IsActiveTool(EditorTools.EditorTool tool);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tool | The [EditorTool](EditorTools.EditorTool.md) to compare with the active tool. |

### Returns

**bool**
Returns true if the tool is active, false if it is not the active tool.

### Description

Test if an [EditorTool](EditorTools.EditorTool.md) is currently the active tool.
