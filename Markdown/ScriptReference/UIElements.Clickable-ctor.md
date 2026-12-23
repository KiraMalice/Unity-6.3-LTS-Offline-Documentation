---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Clickable-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Clickable-ctor.html"
source_sha256: 8d97f112d63496f064bf680cb79162570f407de08d8e5dbdd2e5897d0142a438
---

# Clickable Constructor

## Declaration

```csharp
public Clickable(Unity.Android.Gradle.Manifest.Action handler,
long delay,
long interval);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | The method to call when the clickable is clicked. |
| delay | Determines when the event begins. Value is defined in milliseconds. Applies if delay is greater than `0`. |
| interval | Determines the time delta between event repetition. Value is defined in milliseconds. Applies if interval is greater than `0`. |

### Description

Constructor.

When you use this constructor, a click event is invoked repeatedly at regular intervals
for as long as the pointer is held down on the target element.
  
  
Additional resources: [Clickable.clicked](UIElements.Clickable-clicked.md)

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

public class ClickableEditorWindow : EditorWindow
{
    [MenuItem("Window/UI Toolkit/Clickable Example")]
    public static void ShowWindow()
    {
        var window = GetWindow<ClickableEditorWindow>();
        window.titleContent = new GUIContent("Clickable Example");
    } 

    public void CreateGUI()
    {

        var clickableElement = new VisualElement
        {
            style =
            {
                width = 200,
                height = 40,
                backgroundColor = new Color(0.2f, 0.6f, 0.8f, 1),
                justifyContent = Justify.Center,
                alignItems = Align.Center,
            }
        };
        clickableElement.Add(new Label("Click Me"));

        clickableElement.AddManipulator(new Clickable(() =>
        {
            Debug.Log("Element clicked!");
        }));

        rootVisualElement.Add(clickableElement);
    }
}
```

---

## Declaration

```csharp
public Clickable(Action<EventBase> handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | The method to call when the clickable is clicked. |

### Description

Constructor.

When you use this constructor, the event (usually a [PointerUpEvent](UIElements.PointerUpEvent.md) or a [NavigationSubmitEvent](UIElements.NavigationSubmitEvent.md))
that triggered the click is passed as an argument to the handler method.
  
  
Additional resources: [Clickable.clickedWithEventInfo](UIElements.Clickable-clickedWithEventInfo.md), [Clickable.clicked](UIElements.Clickable-clicked.md)

---

## Declaration

```csharp
public Clickable(Unity.Android.Gradle.Manifest.Action handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handler | The method to call when the clickable is clicked. |

### Description

Constructor.

Additional resources: [Clickable.clicked](UIElements.Clickable-clicked.md)
