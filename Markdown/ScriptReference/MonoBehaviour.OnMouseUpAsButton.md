---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnMouseUpAsButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnMouseUpAsButton.html"
source_sha256: 9337ef8cfbdbe9ea80ec17cb1816955f0ae638d695f08b83fc6e46c25987cd91
---

# [MonoBehaviour](MonoBehaviour.md).OnMouseUpAsButton()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

OnMouseUpAsButton is only called when the mouse is released over the same [Collider](Collider.md) as it was pressed.

This event is sent to all scripts attached to the [Collider](Collider.md). This function is not called on objects that belong to Ignore Raycast layer. This function is called on Colliders and 2D Colliders marked as trigger when the following properties are set to true:
- For 3D physics: [Physics.queriesHitTriggers](Physics-queriesHitTriggers.md)
- For 2D physics: [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md)   
  
[OnMouseUpAsButton](MonoBehaviour.OnMouseUpAsButton.md) can be a [coroutine](../Manual/Coroutines.md).  
  
Additional resources: [OnMouseUp](MonoBehaviour.OnMouseUp.md).  
  
**Note**: New projects created with this version of Unity are pre-configured to use a version of the Input System that doesn't support this callback. To support this callback in your project, change the **Active Input Handling** setting in [Player settings](../Manual/class-PlayerSettings.md) to either **Both** or **Input Manager (Old)**. Using the old Input Manager alone is not recommended for new projects. For more information, refer to [Input](../Manual/Input.md).

```csharp
// Loads the level named "SomeLevel" as a response
// to the user clicking on the object

using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void OnMouseUpAsButton()
    {
        Application.LoadLevel("SomeLevel");
    }
}
```
