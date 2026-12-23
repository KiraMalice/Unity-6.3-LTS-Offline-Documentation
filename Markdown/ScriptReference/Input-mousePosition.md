---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-mousePosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-mousePosition.html"
source_sha256: cf5dd560f511722b544a2c717299279b9a09cdbf8acea9ab98d9b62fafcc79fe
---

# [Input](Input.md).mousePosition

## Declaration

```csharp
public static Vector3 mousePosition;
```

### Description

The current mouse position in pixel coordinates. (Read Only).

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
[Input.mousePosition](Input-mousePosition.md) is a [Vector3](Vector3.md) for compatibility with functions that have [Vector3](Vector3.md) arguments. The z component of the [Vector3](Vector3.md) is always 0.  
  
The bottom-left of the screen or window is at (0, 0).
The top-right of the screen or window is at ([Screen.width](Screen-width.md), [Screen.height](Screen-height.md)).  
  
Note: [Input.mousePosition](Input-mousePosition.md) reports the position of the mouse even when it is not inside the Game View, such as when [Cursor.lockState](Cursor-lockState.md) is set to [CursorLockMode.None](CursorLockMode.None.md). When running in windowed mode with an unconfined cursor, position values smaller than 0 or greater than the screen dimensions ([Screen.width](Screen-width.md),[Screen.height](Screen-height.md)) indicate that the mouse cursor is outside of the game window.  
  
In the following example, the x and y coordinates of the mouse position are printed when the “Fire1” button is clicked.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        if (Input.GetButtonDown("Fire1"))
        {
            Vector3 mousePos = Input.mousePosition;
            {
                Debug.Log(mousePos.x);
                Debug.Log(mousePos.y);
            }
        }
    }
}
```
