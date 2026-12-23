---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarLabel.html"
source_sha256: 7bfc25aaa6d1cb367150a7835732f6447dc9e4a60b6714ead9c3f49d65a49fe9
---

# MainToolbarLabel

class in
UnityEditor.Toolbars

/

Inherits from:[Toolbars.MainToolbarElement](Toolbars.MainToolbarElement.md)

## Declaration

```csharp

```

### Description

A label element for the main toolbar.

To add a label element in the main toolbar, use a static method registered with [MainToolbarElementAttribute](Toolbars.MainToolbarElementAttribute.md) to return this class. To construct the content of the label, use [MainToolbarContent](Toolbars.MainToolbarContent.md).

```csharp
using UnityEditor;
using UnityEditor.Toolbars;
using UnityEngine;

public class MainToolbarLabelExample
{
    [MainToolbarElement("Examples/Information Label", defaultDockPosition = MainToolbarDockPosition.Middle)]
    public static MainToolbarElement InformationLabel()
    {
        return new MainToolbarLabel(new MainToolbarContent("Information", EditorGUIUtility.FindTexture("Search Icon"), "This shows information" ));
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [MainToolbarLabel](Toolbars.MainToolbarLabel-ctor.md) | Specifies the content of a main toolbar label. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [content](Toolbars.MainToolbarElement-content.md) | The MainToolbarContent describes the content of a main toolbar element. For example, text, icon, or tooltip. |
| [displayed](Toolbars.MainToolbarElement-displayed.md) | Specifies whether the `VisualElement` for this toolbar element should be displayed or not. Set to `True` by default. |
| [enabled](Toolbars.MainToolbarElement-enabled.md) | Specifies whether a toolbar element should receive input events. Set to `True` by default. |
| [populateContextMenu](Toolbars.MainToolbarElement-populateContextMenu.md) | Add content to the context menu that appears when you right-click this toolbar element. |
