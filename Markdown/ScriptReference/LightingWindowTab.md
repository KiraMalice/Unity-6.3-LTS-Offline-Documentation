---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingWindowTab.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingWindowTab.html"
source_sha256: e3d7732ea8c243d6ea890235a3fe7baeffd7e88e70fa6b79f876470d97b70b9f
---

# LightingWindowTab

class in
UnityEditor

## Declaration

```csharp

```

### Description

Base class to add custom tabs to the Lighting window.

See also [LightingWindowEnvironmentSection](LightingWindowEnvironmentSection.md).

```csharp
using UnityEditor;
using UnityEditor.Rendering;
using UnityEngine;
using UnityEngine.Rendering;

class CustomLightingTab : LightingWindowTab
{
    public override void OnEnable()
    {
        titleContent = new GUIContent("Custom");
        priority = 1; // This tab will be the second option in the toolbar
    }

    public override void OnGUI()
    {
        EditorGUILayout.LabelField("My Custom Lighting Tab !!");
    }
}
```

In this example, a new section is added in the Lighting window with the name Custom.

### Properties

| Property | Description |
| --- | --- |
| [priority](LightingWindowTab-priority.md) | The priority of the tab in the header toolbar. |
| [titleContent](LightingWindowTab-titleContent.md) | The title of the tab. |

### Public Methods

| Method | Description |
| --- | --- |
| [FocusTab](LightingWindowTab.FocusTab.md) | FocusTab will open the lighting window with this tab selected. |
| [HasHelpGUI](LightingWindowTab.HasHelpGUI.md) | Returns true if window has a doc button in the header. |
| [OnBakeButtonGUI](LightingWindowTab.OnBakeButtonGUI.md) | OnBakeButtonGUI is called to draw a button at the bottom of the tab. |
| [OnDisable](LightingWindowTab.OnDisable.md) | OnDisable is called when this Inspector override is not used anymore. |
| [OnEnable](LightingWindowTab.OnEnable.md) | OnEnable is called when this Inspector override is used. |
| [OnGUI](LightingWindowTab.OnGUI.md) | A callback that is called when drawing the main section of the tab. |
| [OnHeaderSettingsGUI](LightingWindowTab.OnHeaderSettingsGUI.md) | A callback that is called when drawing the header icons in the top right of the tab. |
| [OnSelectionChange](LightingWindowTab.OnSelectionChange.md) | Called when the selection changes. |
| [OnSummaryGUI](LightingWindowTab.OnSummaryGUI.md) | A callback that is called when drawing the bottom section of the tab. |
