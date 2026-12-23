---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarButton.html"
source_sha256: 7934aa3ab4afcca071b24dd8aca9a5b51c0fb8ba296412b1a63e0ba6e1178e3d
---

# MainToolbarButton

class in
UnityEditor.Toolbars

/

Inherits from:[Toolbars.MainToolbarElement](Toolbars.MainToolbarElement.md)

## Declaration

```csharp

```

### Description

Describes the content and behaviour of a button element for the main toolbar.

To add a button element in the main toolbar use a static method registered with [MainToolbarElementAttribute](Toolbars.MainToolbarElementAttribute.md) to return this class.

```csharp
using UnityEditor;
using UnityEditor.Toolbars;
using UnityEngine;

public class MainToolbarButtonExample
{
    [MainToolbarElement("Examples/Open Project Settings", defaultDockPosition = MainToolbarDockPosition.Middle)]
    public static MainToolbarElement ProjectSettingsButton()
    {
        var icon = EditorGUIUtility.IconContent("SettingsIcon").image as Texture2D;
        var content = new MainToolbarContent(icon);
        return new MainToolbarButton(content, () => { SettingsService.OpenProjectSettings(); });
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [MainToolbarButton](Toolbars.MainToolbarButton-ctor.md) | Specify the content and function of a main toolbar button. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [content](Toolbars.MainToolbarElement-content.md) | The MainToolbarContent describes the content of a main toolbar element. For example, text, icon, or tooltip. |
| [displayed](Toolbars.MainToolbarElement-displayed.md) | Specifies whether the `VisualElement` for this toolbar element should be displayed or not. Set to `True` by default. |
| [enabled](Toolbars.MainToolbarElement-enabled.md) | Specifies whether a toolbar element should receive input events. Set to `True` by default. |
| [populateContextMenu](Toolbars.MainToolbarElement-populateContextMenu.md) | Add content to the context menu that appears when you right-click this toolbar element. |
