---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetMouseButtonUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetMouseButtonUp.html"
source_sha256: 566026e1c6c80276ca234577ca34d8ff29219b17f13ec991a36f293d768b43b0
---

# [Input](Input.md).GetMouseButtonUp

## Declaration

```csharp
public static bool GetMouseButtonUp(int button);
```

### Description

Returns true during the frame the user releases the given mouse button.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Call this function from the [MonoBehaviour.Update](MonoBehaviour.Update.md) function, since the state gets reset each frame.
It will not return true until the user has pressed the mouse button and released it again.
*button* values are 0 for left button, 1 for right button, 2 for the middle button.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detects clicks from the mouse and prints a message
    // depending on the click detected.

    void Update()
    {
        if (Input.GetMouseButtonUp(0))
        {
            Debug.Log("Pressed left click.");
        }
        if (Input.GetMouseButtonUp(1))
        {
            Debug.Log("Pressed right click.");
        }
        if (Input.GetMouseButtonUp(2))
        {
            Debug.Log("Pressed middle click.");
        }
    }
}
```
