---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarSlider.html"
source_sha256: 18c2b5b78b961d48d2e04e16240dd63e8857db20d1dada977f94b51421326d30
---

# MainToolbarSlider

class in
UnityEditor.Toolbars

/

Inherits from:[Toolbars.MainToolbarElement](Toolbars.MainToolbarElement.md)

## Declaration

```csharp

```

### Description

A slider element for the main toolbar.

Return an instance of this class through a static method registered with [MainToolbarElementAttribute](Toolbars.MainToolbarElementAttribute.md) to add a slider element in the main toolbar.

```csharp
using UnityEditor;
using UnityEditor.Toolbars;
using UnityEngine;

public class MainToolbarSliderExample
{
    const float k_MinTimeScale = 0f;
    const float k_MaxTimeScale = 10f;

    [MainToolbarElement("Examples/Slider", defaultDockPosition = MainToolbarDockPosition.Middle)]
    public static MainToolbarElement TimeSlider()
    {
        var content = new MainToolbarContent("Time Scale", "Time Scale");
        return new MainToolbarSlider(content, Time.timeScale, k_MinTimeScale, k_MaxTimeScale, OnSliderValueChanged);
    }
    static void OnSliderValueChanged(float newValue)
    {
        Time.timeScale = newValue;
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [MainToolbarSlider](Toolbars.MainToolbarSlider-ctor.md) | Specify the content and function of a main toolbar slider. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [content](Toolbars.MainToolbarElement-content.md) | The MainToolbarContent describes the content of a main toolbar element. For example, text, icon, or tooltip. |
| [displayed](Toolbars.MainToolbarElement-displayed.md) | Specifies whether the `VisualElement` for this toolbar element should be displayed or not. Set to `True` by default. |
| [enabled](Toolbars.MainToolbarElement-enabled.md) | Specifies whether a toolbar element should receive input events. Set to `True` by default. |
| [populateContextMenu](Toolbars.MainToolbarElement-populateContextMenu.md) | Add content to the context menu that appears when you right-click this toolbar element. |
