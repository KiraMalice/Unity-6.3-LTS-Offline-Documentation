---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Clickable-clickedWithEventInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Clickable-clickedWithEventInfo.html"
source_sha256: 44b8553c2262ca2b1183bd7a8d19e4c1975b49dd4af406a949cccd48a7185f5a
---

# [Clickable](UIElements.Clickable.md).clickedWithEventInfo

## Declaration

```csharp

```

### Description

Callback triggered when the target element is clicked, including event data.

See [Clickable.clicked](UIElements.Clickable-clicked.md) for more information on when the `clicked` and
`clickedWithEventInfo` events are invoked.
The callback methods registered to this event should have an [EventBase](UIElements.EventBase.md) parameter and
return no value.
  
  
Additional resources: [Clickable.clicked](UIElements.Clickable-clicked.md)

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
public class ButtonDoubleClickedExample : MonoBehaviour
{
    public UIDocument uiDocument;

    void Start()
    {
        var button = new Button { text = "Press Me" };

        button.style.width = 160;
        button.style.height = 40;

        button.clickable.clickedWithEventInfo += (EventBase evt) =>
        {
            int clickCount = ((IPointerEvent)evt).clickCount;
            if (clickCount == 1)
                Debug.Log("Button was single-clicked.");
            else if (clickCount == 2)
                Debug.Log("Button was double-clicked.");
        };

        uiDocument.rootVisualElement.Add(button);
    }
}
```
