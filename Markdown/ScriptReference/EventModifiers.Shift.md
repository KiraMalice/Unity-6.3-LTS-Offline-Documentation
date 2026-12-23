---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventModifiers.Shift.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventModifiers.Shift.html"
source_sha256: b05b77e2a7f8479626827000b19593ea3765c8de8d34eae513b9150a66300ac6
---

# [EventModifiers](EventModifiers.md).Shift

## Declaration

```csharp

```

### Description

Is Shift held down?

Additional resources: [Event.shift](Event-shift.md).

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
