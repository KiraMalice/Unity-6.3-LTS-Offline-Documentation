---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorTools.ToolManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorTools.ToolManager.html"
source_sha256: cc9810eaca7c3b0a2479f2cb0c8013b4f75cee396a5fcab37c4388c504547fcb
---

# ToolManager

class in
UnityEditor.EditorTools

## Declaration

```csharp

```

### Description

This class manipulates editor tools in the Scene view.

### Static Properties

| Property | Description |
| --- | --- |
| [activeContextType](EditorTools.ToolManager-activeContextType.md) | Gets the type of EditorToolContext that is currently active. The default value is GameObjectToolContext. |
| [activeToolType](EditorTools.ToolManager-activeToolType.md) | Gets the type of the EditorTool that is currently active. |

### Static Methods

| Method | Description |
| --- | --- |
| [IsActiveContext](EditorTools.ToolManager.IsActiveContext.md) | Test if an EditorToolContext is currently the active tool context. |
| [IsActiveTool](EditorTools.ToolManager.IsActiveTool.md) | Test if an EditorTool is currently the active tool. |
| [RefreshAvailableTools](EditorTools.ToolManager.RefreshAvailableTools.md) | Call RefreshAvailableTools to rebuild the contents of the Scene View Tools Overlay. |
| [RestorePreviousPersistentTool](EditorTools.ToolManager.RestorePreviousPersistentTool.md) | Sets the last-used global EditorTool as the active tool. |
| [RestorePreviousTool](EditorTools.ToolManager.RestorePreviousTool.md) | Sets the last-used EditorTool as the active tool. |
| [SetActiveContext](EditorTools.ToolManager.SetActiveContext.md) | Sets the active EditorToolContext. |
| [SetActiveTool](EditorTools.ToolManager.SetActiveTool.md) | Sets the active EditorTool. |

### Events

| Event | Description |
| --- | --- |
| [activeContextChanged](EditorTools.ToolManager-activeContextChanged.md) | Defines an event handler for when the active EditorToolContext changes. |
| [activeContextChanging](EditorTools.ToolManager-activeContextChanging.md) | Defines an event handler for when the active EditorToolContext will change. |
| [activeToolChanged](EditorTools.ToolManager-activeToolChanged.md) | Defines an event handler for when the active tool changes. |
| [activeToolChanging](EditorTools.ToolManager-activeToolChanging.md) | Defines an event handler for when the active tool changes. |
