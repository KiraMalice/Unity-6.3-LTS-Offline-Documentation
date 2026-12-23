---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.IOverrideToolbar.PopulateToolbar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.IOverrideToolbar.PopulateToolbar.html"
source_sha256: b2197ec13b186ab39149579a0323de919c3641614bccb0b5d527e5f54ec3349b
---

# [IOverrideToolbar](Toolbars.IOverrideToolbar.md).PopulateToolbar

## Declaration

```csharp
public void PopulateToolbar(Toolbars.OverridableToolbar toolbarType,
List<string> elements);
```

### Parameters

| Parameter | Description |
| --- | --- |
| toolbarType | The built-in toolbar to override. |
| elements | List of the built-in toolbar's default element IDs. |

### Description

Overrides the contents of built-in toolbars.

This method is called before populating contents of built-in toolbars that support overriding. Use [toolbarType](Toolbars.IOverrideToolbar-toolbarType.md) to check which toolbar this method is called for. Change the [elements](Toolbars.IOverrideToolbar-elements.md) list to remove or reorder the built-in elements, or add the [EditorToolbarElementAttribute](Toolbars.EditorToolbarElementAttribute.md) IDs of custom elements.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.EditorTools;
using UnityEditor.Toolbars;

[EditorTool("Custom Tool")]
public class CustomTool : EditorTool { }

[CustomEditor(typeof(CustomTool))]
public class CustomToolSettings : Editor, IOverrideToolbar
{
    public void PopulateToolbar(OverridableToolbar toolbarType, List<string> elements)
    {
        switch (toolbarType)
        {
            case OverridableToolbar.ToolSettings:
                // Add a custom button at the end of the Scene view's 'Tool Settings' toolbar
                elements.Add(CustomToolSettingsButton.k_ID);
                break;

            case OverridableToolbar.ViewOptions:
                // Remove '2D' and 'Audio' buttons from the Scene view's 'View Options' toolbar
                elements.Remove("SceneView/2D");
                elements.Remove("SceneView/Audio");
                break;
        }
    }
}

[EditorToolbarElement(k_ID)]
public class CustomToolSettingsButton : EditorToolbarButton
{
    public const string k_ID = "Custom Tool/Settings Button";
    CustomToolSettingsButton() { text = "SB"; }
}
```
