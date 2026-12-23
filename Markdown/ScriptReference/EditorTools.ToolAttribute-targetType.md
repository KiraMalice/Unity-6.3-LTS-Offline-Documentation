---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.ToolAttribute-targetType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.ToolAttribute-targetType.html"
source_sha256: f0c2f56da3de28cf67b30c717033be25bc68dd79bac695c367ca2f6420e67b09
---

# [ToolAttribute](EditorTools.ToolAttribute.md).targetType

## Declaration

```csharp
public Type targetType;
```

### Description

Set to the type that this [EditorTool](EditorTools.EditorTool.md) or [EditorToolContext](EditorTools.EditorToolContext.md) can edit. Set to null if the tool is not specific to a [Component](Component.md) and should be available at any time.

A Global tool or tool context is always available in the toolbar menu. A [Component](Component.md) tool is only available when the current selection contains a matching target type.
