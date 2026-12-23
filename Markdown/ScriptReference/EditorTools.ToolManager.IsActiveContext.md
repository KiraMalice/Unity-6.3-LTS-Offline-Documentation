---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.ToolManager.IsActiveContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.ToolManager.IsActiveContext.html"
source_sha256: 7f1223b87c316f5e5df9898690f9354fcf064be99ee6746caa77c156942e0fed
---

# [ToolManager](EditorTools.ToolManager.md).IsActiveContext

## Declaration

```csharp
public static bool IsActiveContext(EditorTools.EditorToolContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The [EditorToolContext](EditorTools.EditorToolContext.md) to compare with the active tool context. |

### Returns

**bool**
Returns true if the context is active, false if it is not the active context.

### Description

Test if an [EditorToolContext](EditorTools.EditorToolContext.md) is currently the active tool context.
