---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Clickable-clicked.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Clickable-clicked.html"
source_sha256: dd56cb7236cdce7e42e1949d004eaafbc258ad64fc66e84763920ad06a9bba14
---

# [Clickable](UIElements.Clickable.md).clicked

## Declaration

```csharp

```

### Description

Callback triggered when the target element is clicked.

The `clicked` and `clickedWithEventInfo` events are invoked when any of the following conditions occur:

- The target receives a [NavigationSubmitEvent](UIElements.NavigationSubmitEvent.md).
- The target receives a [PointerDownEvent](UIElements.PointerDownEvent.md) followed by a [PointerUpEvent](UIElements.PointerUpEvent.md).

If the `delay` and `interval` optional constructor parameters are used, then the `clicked` event is
considered repeatable and is instead invoked when any of the following conditions occur:

- The target receives a [NavigationSubmitEvent](UIElements.NavigationSubmitEvent.md).
- The target just received a [PointerDownEvent](UIElements.PointerDownEvent.md).
- The target has received a [PointerDownEvent](UIElements.PointerDownEvent.md) and the pointer button has been held down for a given period of time.

If the `clicked` event is repeatable, then the first repeated click occurs after an amount of time
corresponding to the `delay` parameter, and subsequent clicks occur after amounts of time corresponding
to the `interval` parameter.  
  
 The callback methods registered to this event should have no parameters and return no value.  
  
 This manipulator makes use of pointer capture.
  
  
Additional resources: [Clickable.clickedWithEventInfo](UIElements.Clickable-clickedWithEventInfo.md), [NavigationSubmitEvent](UIElements.NavigationSubmitEvent.md), [PointerDownEvent](UIElements.PointerDownEvent.md), [PointerCaptureEvent](UIElements.PointerCaptureEvent.md)

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.UIElements;

public class ButtonExample : EditorWindow
{
    [MenuItem("Window/Button Example")]
    public static void ShowExample()
    {
        GetWindow<ButtonExample>();
    }

    void CreateGUI()
    {
        var button = new Button { text = "Click me" };
        button.clicked += OnClick;

        rootVisualElement.Add(button);
    }

    void OnClick()
    {
        Debug.Log("Clicked!");
    }
}
```
