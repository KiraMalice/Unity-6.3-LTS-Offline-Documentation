---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.IOverrideToolbar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.IOverrideToolbar.html"
source_sha256: 494f595ef68e2fc1a22c38e6527453e70885b55ed036df57685c48f05a6cf050
---

# IOverrideToolbar

interface in
UnityEditor.Toolbars

## Declaration

```csharp

```

### Description

Interface for [EditorTool](EditorTools.EditorTool.md) or [EditorToolContext](EditorTools.EditorToolContext.md) editor to override the contents of built-in toolbars.

When you implement an [Editor](Editor.md) for [EditorTool](EditorTools.EditorTool.md) or [EditorToolContext](EditorTools.EditorToolContext.md), it replaces the built-in Tool Settings toolbar's contents. Use this interface to override the toolbar content instead of replacing it. You can also change the contents of toolbars other than Tool Settings. Refer to [OverridableToolbar](Toolbars.OverridableToolbar.md) for a list of toolbars that support content overriding.

### Public Methods

| Method | Description |
| --- | --- |
| [PopulateToolbar](Toolbars.IOverrideToolbar.PopulateToolbar.md) | Overrides the contents of built-in toolbars. |
