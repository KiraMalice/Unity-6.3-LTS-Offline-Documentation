---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnMouseEnter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnMouseEnter.html"
source_sha256: 00958602ba6df843f004d623069f2709267d1e5c8aff6be7000566a5cd1953d8
---

# [MonoBehaviour](MonoBehaviour.md).OnMouseEnter()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called when the mouse enters the [Collider](Collider.md).

The corresponding [OnMouseOver](MonoBehaviour.OnMouseOver.md) function is called while the mouse
stays over the object and [OnMouseExit](MonoBehaviour.OnMouseExit.md) is called when it moves away.  
  
This event is sent to all scripts attached to the [Collider](Collider.md). This function is not called on objects that belong to Ignore Raycast layer.  
  
This function is called on Colliders and 2D Colliders marked as trigger when the following properties are set to true:

- For 3D physics: [Physics.queriesHitTriggers](Physics-queriesHitTriggers.md)
- For 2D physics: [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md)

`OnMouseEnter` can be a [coroutine](../Manual/Coroutines.md).  
  
Additional resources: [OnMouseOver](MonoBehaviour.OnMouseOver.md), [OnMouseExit](MonoBehaviour.OnMouseExit.md).  
  
**Note**: New projects created with this version of Unity are pre-configured to use a version of the Input System that doesn't support this callback. To support this callback in your project, change the **Active Input Handling** setting in [Player settings](../Manual/class-PlayerSettings.md) to either **Both** or **Input Manager (Old)**. Using the old Input Manager alone is not recommended for new projects. For more information, refer to [Input](../Manual/Input.md).

```csharp
// Change the mesh color in response to mouse actions.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Renderer rend;

    void Start()
    {
        rend = GetComponent<Renderer>();
    }

    // The mesh goes red when the mouse is over it...
    void OnMouseEnter()
    {
        rend.material.color = Color.red;
    }

    // ...the red fades out to cyan as the mouse is held over...
    void OnMouseOver()
    {
        rend.material.color -= new Color(0.1F, 0, 0) * Time.deltaTime;
    }

    // ...and the mesh finally turns white when the mouse moves away.
    void OnMouseExit()
    {
        rend.material.color = Color.white;
    }
}
```
