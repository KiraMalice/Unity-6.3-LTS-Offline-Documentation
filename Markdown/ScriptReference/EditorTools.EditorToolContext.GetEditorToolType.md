---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.EditorToolContext.GetEditorToolType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.EditorToolContext.GetEditorToolType.html"
source_sha256: 45b082f2497edb7128cb79f61dbbca4984d9d1413ec13370153a534c01926afc
---

# [EditorToolContext](EditorTools.EditorToolContext.md).GetEditorToolType

## Declaration

```csharp
protected Type GetEditorToolType(Tool tool);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tool | The [Tool](Tool.md) that needs to be resolved to an [EditorTool](EditorTools.EditorTool.md) type. |

### Returns

**Type**
An [EditorTool](EditorTools.EditorTool.md) type for the requested [Tool](Tool.md).

### Description

Defines the [EditorTool](EditorTools.EditorTool.md) type for a given [Tool](Tool.md).

This function resolves the correct [EditorTool](EditorTools.EditorTool.md) type for the active context. Unity only invokes it for manipulation tools, such as [Tool.Move](Tool.Move.md), [Tool.Rotate](Tool.Rotate.md), [Tool.Scale](Tool.Scale.md), [Tool.Rect](Tool.Rect.md), and [Tool.Transform](Tool.Transform.md).
