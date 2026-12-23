---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventModifiers.CapsLock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventModifiers.CapsLock.html"
source_sha256: 671a6c3d0af31d5ea731ef801a975fcbd4e3ff27c4dc5bae5b653cd1ac9f77b3
---

# [EventModifiers](EventModifiers.md).CapsLock

## Declaration

```csharp

```

### Description

Is Caps Lock on?

Additional resources: [Event.capsLock](Event-capsLock.md).

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
public class Example : MonoBehaviour
{
    // Prints CapsLock on/off depending on the state of the capslock key.

    void OnEnable()
    {
        var textField = new TextField();
        textField.RegisterCallback<KeyDownEvent>(e =>
        {
            if ((e.modifiers & EventModifiers.CapsLock) != 0)
            {
                Debug.Log("CapsLock on.");
            }
            else
            {
                Debug.Log("CapsLock off.");
            }
        }, TrickleDown.TrickleDown);
        GetComponent<UIDocument>().rootVisualElement.Add(textField);
    }
}
```
