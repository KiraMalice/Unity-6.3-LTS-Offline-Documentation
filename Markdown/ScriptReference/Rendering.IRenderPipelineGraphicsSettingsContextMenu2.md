---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu2.html"
source_sha256: 46047a8e8c3a4c080bd4b055874aa509e712e47d285c95fd9d195e9760ccedfc
---

# IRenderPipelineGraphicsSettingsContextMenu2

interface in
UnityEditor.Rendering

## Declaration

```csharp

```

### Description

Interface for modifying the contextual menu of all [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) in the Inspector.

Use this interface to add your own custom commands in the contextual menu of all [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md). The menu added here will appears in each contextual menu in \*\*Edit\*\* > \*\*Project Settings\*\* > \*\*Graphics\*\*.

```csharp
using UnityEditor;
using UnityEditor.Rendering;
using UnityEngine.UIElements;

struct DummyMenuForAll : IRenderPipelineGraphicsSettingsContextMenu2
{
    // The lower the priority, the higher the added command appears in the menu
    public int priority => 0;
        
    public void PopulateContextMenu(IRenderPipelineGraphicsSettings setting, SerializedProperty _, ref GenericMenu menu)
    {
        // Add specific commands that appear when you select the contextual menu button 
        // of all IRenderPipelineGraphicsSettings in Edit > Project Settings > Graphics. 
        menu.AddItem("Log type", false, () => Debug.Log(settings.GetType()));
        
        // As modifications are not recommended at runtime, check
        // EditorApplication.isPlaying before modifying any data.
        if (EditorApplication.isPlaying)
            menu.AddDisabledItem("Custom Reset", false);
        else
            menu.AddItem("Custom Reset", false, () =>settings.Reset());
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [priority](Rendering.IRenderPipelineGraphicsSettingsContextMenu2-priority.md) | Priority for sorting the added commands in the contextual menu among the other commands. |

### Public Methods

| Method | Description |
| --- | --- |
| [PopulateContextMenu](Rendering.IRenderPipelineGraphicsSettingsContextMenu2.PopulateContextMenu.md) | Populate a context menu with custom methods for all IRenderPipelineGraphicsSettings. |
