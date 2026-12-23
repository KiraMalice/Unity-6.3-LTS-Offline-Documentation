---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorToolContext.ResolveTool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorToolContext.ResolveTool.html"
source_sha256: ab4251a891564b849400d4f5b4ba624116c45d8a40bd7e732c44bd1d755d415e
---

# [EditorToolContext](EditorTools.EditorToolContext.md).ResolveTool

## Declaration

```csharp
public Type ResolveTool(Tool tool);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tool | The [Tool](Tool.md) to resolve to an [EditorTool](EditorTools.EditorTool.md) type. |

### Returns

**Type**
An [EditorTool](EditorTools.EditorTool.md) type for the requested [Tool](Tool.md).

### Description

Returns the matching [EditorTool](EditorTools.EditorTool.md) type for the specified [Tool](Tool.md) given the context.
