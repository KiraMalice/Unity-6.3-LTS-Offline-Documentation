---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EventModifiers.FunctionKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EventModifiers.FunctionKey.html"
source_sha256: c75841b636742cc2ab068be997917eb4de7b360a48ff879872abe92c6416b7a8
---

# [EventModifiers](EventModifiers.md).FunctionKey

## Declaration

```csharp

```

### Description

Determines whether the current key press is a function key.

Function keys include the arrow keys, backspace, page up/down, as well as most non-printable keys.  
  
 Additional resources: [Event.functionKey](Event-functionKey.md).

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
public class Example : MonoBehaviour
{
    // Detects if a function Key was pressed. If a
    // function key was pressed, prints its key code.

    void OnEnable()
    {
        var textField = new TextField();
        textField.RegisterCallback<KeyDownEvent>(e =>
        {
            if ((e.modifiers & EventModifiers.FunctionKey) != 0)
            {
                Debug.Log("Pressed: " + e.keyCode);
            }
        }, TrickleDown.TrickleDown);
        GetComponent<UIDocument>().rootVisualElement.Add(textField);
    }
}
```
