---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventModifiers.Alt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventModifiers.Alt.html"
source_sha256: 09c23de4f7ee6f8d9fc52c11c188851201b5da34b7e731e521b4cb3e2467131c
---

# [EventModifiers](EventModifiers.md).Alt

## Declaration

```csharp

```

### Description

Is Alt/Option key held down?

Additional resources: [Event.alt](Event-alt.md).

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
public class Example : MonoBehaviour
{
    // Prints Option or Alt key was pressed depending on the
    // platform where this script is running.

    void OnEnable()
    {
        var button = new Button();
        button.RegisterCallback<ClickEvent>(e =>
        {
            if ((e.modifiers & EventModifiers.Alt) != 0)
            {
                if (Application.platform == RuntimePlatform.OSXEditor)
                {
                    Debug.Log("Option key was pressed");
                }
                else if (Application.platform == RuntimePlatform.WindowsEditor)
                {
                    Debug.Log("Alt Key was pressed!");
                }
            }
        });
        GetComponent<UIDocument>().rootVisualElement.Add(button);
    }
}
```
