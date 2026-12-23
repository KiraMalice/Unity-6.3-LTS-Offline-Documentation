---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnMouseUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnMouseUp.html"
source_sha256: 1448151f59d457af2dfc25c3e9bc12402d4e5ea9835ac7da7324514ef1b4a692
---

# [MonoBehaviour](MonoBehaviour.md).OnMouseUp()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called on releasing the mouse button while the mouse pointer is over the Collider attached to this GameObject.

The key factor is where the mouse button is released rather than where it was initially pressed down:

- If you press the mouse button down anywhere, then move the cursor over the collider and release, `OnMouseUp` is called on that collider.
- If you press the button over a collider, move the mouse away, and release, `OnMouseUp` is not called on that collider.

For button-like behavior (requiring both press and release over the same collider), use [MonoBehaviour.OnMouseUpAsButton](MonoBehaviour.OnMouseUpAsButton.md).  
  
This event is sent to all scripts attached to the [Collider](Collider.md). This function is not called on objects that belong to Ignore Raycast layer. This function is called on Colliders and 2D Colliders marked as trigger when the following properties are set to true:

- For 3D physics: [Physics.queriesHitTriggers](Physics-queriesHitTriggers.md)
- For 2D physics: [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md)

[OnMouseUp](MonoBehaviour.OnMouseUp.md) can be a [coroutine](../Manual/Coroutines.md).  
  
Additional resources: [OnMouseDown](MonoBehaviour.OnMouseDown.md), [OnMouseDrag](MonoBehaviour.OnMouseDrag.md).  
  
**Note**: New projects created with this version of Unity are pre-configured to use a version of the Input System that doesn't support this callback. To support this callback in your project, change the **Active Input Handling** setting in [Player settings](../Manual/class-PlayerSettings.md) to either **Both** or **Input Manager (Old)**. Using the old Input Manager alone is not recommended for new projects. For more information, refer to [Input](../Manual/Input.md).

```csharp
// Register when mouse dragging has ended. OnMouseUp is called
// when the mouse button is released.

using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void OnMouseUp()
    {
        // If the user releases the mouse button while over the GameObject with this script attached, output this message
        Debug.Log("Drag ended!");
    }
}
```
