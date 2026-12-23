---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnMouseDrag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnMouseDrag.html"
source_sha256: 0c21b6f095e9f48cbbfe0f42a0a3149ae6b3abe289fdc9f86ad6f993b65ba7c7
---

# [MonoBehaviour](MonoBehaviour.md).OnMouseDrag()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

OnMouseDrag is called when the user has clicked on a [Collider](Collider.md) and is still holding down the mouse.

OnMouseDrag is called every frame while the mouse is down.  
  
This event is sent to all scripts attached to the [Collider](Collider.md). This function is not called on objects that belong to Ignore Raycast layer.  
  
This function is called on Colliders and 2D Colliders marked as trigger when the following properties are set to true:

- For 3D physics: [Physics.queriesHitTriggers](Physics-queriesHitTriggers.md)
- For 2D physics: [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md)

`OnMouseDrag` can be a [coroutine](../Manual/Coroutines.md).  
  
**Note**: New projects created with this version of Unity are pre-configured to use a version of the Input System that doesn't support this callback. To support this callback in your project, change the **Active Input Handling** setting in [Player settings](../Manual/class-PlayerSettings.md) to either **Both** or **Input Manager (Old)**. Using the old Input Manager alone is not recommended for new projects. For more information, refer to [Input](../Manual/Input.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Renderer rend;

    void Start()
    {
        rend = GetComponent<Renderer>();
    }

    void OnMouseDrag()
    {
        rend.material.color -= Color.white * Time.deltaTime;
    }
}
```
