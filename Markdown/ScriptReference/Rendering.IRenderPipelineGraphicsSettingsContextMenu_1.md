---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu_1.html"
source_sha256: c958dca90b33d5d83d44439867adcf92ebceb6876f27b26d15c9b1346e85c64a
---

**Method group is Obsolete**

# IRenderPipelineGraphicsSettingsContextMenu<T0>

interface in
UnityEditor.Rendering

  

Implements interfaces:[IRenderPipelineGraphicsSettingsContextMenu](Rendering.IRenderPipelineGraphicsSettingsContextMenu.md)

## Declaration

```csharp
Obsolete
```

### Description

Allows to modify the contextual menu of [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) in the inspector.

```csharp
using UnityEditor;
using UnityEditor.Rendering;
using UnityEngine.UIElements;

struct DummyAMenu : IRenderPipelineGraphicsSettingsContextMenu<DummyA>
{
    public int priority => 0;

    static void Increment(DummyA a) => a.myInt++;

    public void PopulateContextMenu(DummyA setting, PropertyDrawer _, ref GenericDropdownMenu menu)
    {
        if (!EditorApplication.isPlaying)
            menu.AddItem("Try Increment", false, () => Increment(setting));
        else
            menu.AddDisabledItem("Try Increment", false);
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [PopulateContextMenu](Rendering.IRenderPipelineGraphicsSettingsContextMenu_1.PopulateContextMenu.md) | Allows to populate context menu with custom methods for your IRenderPipelineGraphicsSettings. |
