---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu2_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu2_1.html"
source_sha256: 370f5bc002c3d8bea6db81f99bbfbda614f0d240d259ddbc4449a1cc9e6afcf1
---

# IRenderPipelineGraphicsSettingsContextMenu2\_1

interface in
UnityEditor.Rendering

  

Implements interfaces:[IRenderPipelineGraphicsSettingsContextMenu2](Rendering.IRenderPipelineGraphicsSettingsContextMenu2.md)

## Declaration

```csharp

```

### Description

Interface for modifying the contextual menu of a [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) in the Inspector.

Use this interface to add your own custom commands in the contextual menu of a [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md). The type of the [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) affected is given by the generic argument. The menu added here will appears in the matching contextual menu in \*\*Edit\*\* > \*\*Project Settings\*\* > \*\*Graphics\*\*.

```csharp
using UnityEditor;
using UnityEditor.Rendering;
using UnityEngine.UIElements;

struct DummyAMenu : IRenderPipelineGraphicsSettingsContextMenu2<DummyA>
{
    // The lower the priority, the higher the added command appears in the menu
    public int priority => 0;

    public void PopulateContextMenu(DummyA setting, SerializedProperty _, ref GenericMenu menu)
    {
        // Add specific commands that appear when you select the contextual menu button 
        // of a DummyA in **Edit** > **Project Settings** > **Graphics**. It will not appear for other types.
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

### Public Methods

| Method | Description |
| --- | --- |
| [PopulateContextMenu](Rendering.IRenderPipelineGraphicsSettingsContextMenu2_1.PopulateContextMenu.md) | Populate a context menu with custom methods for your IRenderPipelineGraphicsSettings. |
