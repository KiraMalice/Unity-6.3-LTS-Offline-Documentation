---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Focusable.Focus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Focusable.Focus.html"
source_sha256: f9effc1acbb15533bf2d45d6b35b4f5fdbe7c0b835a9095365f0a76e38af9ad5
---

# [Focusable](UIElements.Focusable.md).Focus

## Declaration

```csharp
public void Focus();
```

### Description

Attempts to give the focus to this element.

The element might not become focused if:

- The element cannot be [focused](UIElements.Focusable-canGrabFocus.md).
- The element [delegates its focus](UIElements.Focusable-delegatesFocus.md).

A Panel's current focused element can be retrieved using its FocusController's focusedElement property.  
  
 As long as an element is focused, it receives all keyboard and navigation events sent to its Panel.  
  
 If a focus change is requested during another event's propagation, the change is only applied
after all the events currently in the event queue have been fully dispatched and propagated.
  
  
Additional resources: [IFocusRing](UIElements.IFocusRing.md), [FocusController.focusedElement](UIElements.FocusController-focusedElement.md)

```csharp
using UnityEngine;
using UnityEngine.UIElements;

[RequireComponent(typeof(UIDocument))]
public class FocusExample : MonoBehaviour
{
    void OnEnable()
    {
        var startGameButton = GetComponent<UIDocument>().rootVisualElement.Q<Button>("StartGame");

        startGameButton.RegisterCallback<FocusInEvent>(ev =>
        {
            Debug.Log("FocusInEvent: button is focused and can be activated with keyboard or gamepad input.");
        });

        Debug.Log("Calling startGameButton.Focus().");
        startGameButton.Focus();

        var isFocused = startGameButton.focusController.focusedElement == startGameButton;
        Debug.Log("Immediately after startGameButton.Focus(): isFocused=" + isFocused);

        // Expected output:
        // > Calling startGameButton.Focus().
        // > FocusInEvent: button is focused and can be activated with keyboard or gamepad input.
        // > Immediately after startGameButton.Focus(): isFocused=true
    }
}
```
