---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnMouseDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnMouseDown.html"
source_sha256: 3ed760ed18c37f4b459be3c09b6e1de2fe7a2fddedb3bd1e7cea2afae6ba4f3d
---

# [MonoBehaviour](MonoBehaviour.md).OnMouseDown()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

[OnMouseDown](MonoBehaviour.OnMouseDown.md) is called when the user presses the left mouse button while over the [Collider](Collider.md).

This event is sent to all scripts of the GameObject with [Collider](Collider.md). Scripts of the parent or child objects do not receive this event.  
  
When multiple cameras are present, to determine if the mouse is over a collider, Unity uses the camera that is rendering to the screen where the mouse is. For most cases, this is [Camera.main](Camera-main.md), but with multiple cameras or custom setups it might differ. If you need more control, use [Camera.ScreenPointToRay](Camera.ScreenPointToRay.md) with a specific camera and perform your own raycasts in scripts.  
  
This function is not called on objects that belong to Ignore Raycast layer.  
  
This function is called on Colliders and 2D Colliders marked as trigger when the following properties are set to true:

- For 3D physics: [Physics.queriesHitTriggers](Physics-queriesHitTriggers.md)
- For 2D physics: [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md)

`OnMouseDown` can be a [coroutine](../Manual/Coroutines.md).  
  
**Note**: New projects created with this version of Unity are pre-configured to use a version of the Input System that doesn't support this callback. To support this callback in your project, change the **Active Input Handling** setting in [Player settings](../Manual/class-PlayerSettings.md) to either **Both** or **Input Manager (Old)**. Using the old Input Manager alone is not recommended for new projects. For more information, refer to [Input](../Manual/Input.md).

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void OnMouseDown()
    {
        // Destroy the gameObject after clicking on it
        Destroy(gameObject);
    }
}
```
