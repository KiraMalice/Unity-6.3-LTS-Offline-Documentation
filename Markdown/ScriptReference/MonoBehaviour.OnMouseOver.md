---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnMouseOver.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnMouseOver.html"
source_sha256: a334b4fb6f5543414153ad326dc4e34d912e91976ffe10c58c2ba7caca14186f
---

# [MonoBehaviour](MonoBehaviour.md).OnMouseOver()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called every frame while the mouse is over the [Collider](Collider.md).

A call to [OnMouseEnter](MonoBehaviour.OnMouseEnter.md) occurs on the first frame the mouse is over the object.
OnMouseOver is then called each frame until the mouse moves away, at which point [OnMouseExit](MonoBehaviour.OnMouseExit.md)
is called.  
  
This event is sent to all scripts attached to the [Collider](Collider.md). This function is not called on objects that belong to Ignore Raycast layer.  
  
This function is called on Colliders and 2D Colliders marked as trigger when the following properties are set to true:

- For 3D physics: [Physics.queriesHitTriggers](Physics-queriesHitTriggers.md)
- For 2D physics: [Physics2D.queriesHitTriggers](Physics2D-queriesHitTriggers.md)

`OnMouseOver` can be a [coroutine](../Manual/Coroutines.md).  
  
**Note**: New projects created with this version of Unity are pre-configured to use a version of the Input System that doesn't support this callback. To support this callback in your project, change the **Active Input Handling** setting in [Player settings](../Manual/class-PlayerSettings.md) to either **Both** or **Input Manager (Old)**. Using the old Input Manager alone is not recommended for new projects. For more information, refer to [Input](../Manual/Input.md).

```csharp
//Attach this script to a GameObject to have it output messages when your mouse hovers over it.
using UnityEngine;

public class OnMouseOverExample : MonoBehaviour
{
    void OnMouseOver()
    {
        //If your mouse hovers over the GameObject with the script attached, output this message
        Debug.Log("Mouse is over GameObject.");
    }

    void OnMouseExit()
    {
        //The mouse is no longer hovering over the GameObject so output this message each frame
        Debug.Log("Mouse is no longer on GameObject.");
    }
}
```

Another example:

```csharp
// This second example changes the GameObject's color to red when the mouse hovers over it
// Ensure the GameObject has a MeshRenderer

using UnityEngine;

public class OnMouseOverColor : MonoBehaviour
{
    //When the mouse hovers over the GameObject, it turns to this color (red)
    Color m_MouseOverColor = Color.red;

    //This stores the GameObject’s original color
    Color m_OriginalColor;

    //Get the GameObject’s mesh renderer to access the GameObject’s material and color
    MeshRenderer m_Renderer;

    void Start()
    {
        //Fetch the mesh renderer component from the GameObject
        m_Renderer = GetComponent<MeshRenderer>();
        //Fetch the original color of the GameObject
        m_OriginalColor = m_Renderer.material.color;
    }

    void OnMouseOver()
    {
        // Change the color of the GameObject to red when the mouse is over GameObject
        m_Renderer.material.color = m_MouseOverColor;
    }

    void OnMouseExit()
    {
        // Reset the color of the GameObject back to normal
        m_Renderer.material.color = m_OriginalColor;
    }
}
```
