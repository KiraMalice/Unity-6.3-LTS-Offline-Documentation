---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventModifiers.Control.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventModifiers.Control.html"
source_sha256: c6d21540881a2fdf7f0e59f0d1dc1e52c3a3f0cd9f4c117e910da01e75080347
---

# [EventModifiers](EventModifiers.md).Control

## Declaration

```csharp

```

### Description

Is Control key held down?

Additional resources: [Event.control](Event-control.md).

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
public class Example : MonoBehaviour
{
    void OnEnable()
    {
        var button = new Button();
        button.RegisterCallback<ClickEvent>(e =>
        {
            if ((e.modifiers & EventModifiers.Control) != 0)
            {
                if ((e.modifiers & EventModifiers.Shift) != 0)
                    Debug.Log("Control+Shift is pressed");
                else
                    Debug.Log("Control is pressed");
            }
            else if ((e.modifiers & EventModifiers.Shift) != 0)
            {
                Debug.Log("Shift is pressed");
            }
        });
        GetComponent<UIDocument>().rootVisualElement.Add(button);
    }
}
```
