---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseButton.html"
source_sha256: bc7db0cf30d14a4608a6aff1ee4067a59b88e1f2b507c196bd9c91764be197f7
---

# MouseButton

enumeration

## Declaration

```csharp

```

### Description

Enumerates the mouse buttons to identify specific mouse button interactions.

Use this enumeration for mouse-related events to identify and respond to specific mouse button interactions.
For example, you can check the [Button](UIElements.Button.md) property of a mouse event to determine which button triggered the event.
  
  
Additional resources: [Button](UIElements.Button.md), [MouseDownEvent](UIElements.MouseDownEvent.md), [PointerDownEvent](UIElements.PointerDownEvent.md)
  
  
The following example shows how to use the MouseButton enumeration.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.UIElements;

public class MouseButtonExample : EditorWindow
{
    [MenuItem("Window/Mouse Button Example")]
    public static void ShowExample()
    {
        GetWindow<MouseButtonExample>();
    }
    
    void CreateGUI()
    {
        var button = new Button { text = "Click me" };
        button.RegisterCallback<PointerDownEvent>(OnPointerDown, TrickleDown.TrickleDown); // Use TrickleDown phase

        rootVisualElement.Add(button);
    }

    private void OnPointerDown(PointerDownEvent evt)
    {
        switch ((MouseButton)evt.button)
        {
            case MouseButton.LeftMouse:
                Debug.Log("Left mouse button clicked");
                break;
            case MouseButton.RightMouse:
                Debug.Log("Right mouse button clicked");
                break;
            case MouseButton.MiddleMouse:
                Debug.Log("Middle mouse button clicked");
                break;
            default:
                Debug.Log("Unknown mouse button clicked");
                break;
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [LeftMouse](UIElements.MouseButton.LeftMouse.md) | Represents the left mouse button. Typically used for selection or activation. |
| [RightMouse](UIElements.MouseButton.RightMouse.md) | Represents the right mouse button. Typically used to open context menus. |
| [MiddleMouse](UIElements.MouseButton.MiddleMouse.md) | Represents the middle mouse button. |
