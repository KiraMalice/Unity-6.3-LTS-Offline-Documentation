---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventModifiers.Command.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventModifiers.Command.html"
source_sha256: 9494006fbb2191dca8de524cee813ae7a518c27aef163276917dc0e5356a27f6
---

# [EventModifiers](EventModifiers.md).Command

## Declaration

```csharp

```

### Description

Is Command/Windows key held down?

Additional resources: [Event.command](Event-command.md).

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
public class Example : MonoBehaviour
{
    // Prints Command/Windows key was pressed depending on the
    // platform where this script is running.

    void OnEnable()
    {
        var textField = new TextField();
        textField.RegisterCallback<KeyDownEvent>(e =>
        {
            if ((e.modifiers & EventModifiers.Command) != 0)
            {
                if (Application.platform == RuntimePlatform.OSXEditor)
                {
                    Debug.Log("Command key was pressed");
                }
                else if (Application.platform == RuntimePlatform.WindowsEditor)
                {
                    Debug.Log("Windows Key was pressed!");
                }
            }
        }, TrickleDown.TrickleDown);
        GetComponent<UIDocument>().rootVisualElement.Add(textField);
    }
}
```
