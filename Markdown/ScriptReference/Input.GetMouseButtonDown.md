---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetMouseButtonDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetMouseButtonDown.html"
source_sha256: 30360ae3ea5ee828488031e2bc2352f867fe65ea972fa9ea600a4961378f9a5f
---

# [Input](Input.md).GetMouseButtonDown

## Declaration

```csharp
public static bool GetMouseButtonDown(int button);
```

### Description

Returns true during the frame the user pressed the given mouse button.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Call this function from the [MonoBehaviour.Update](MonoBehaviour.Update.md) function, since the state gets reset each frame.
It will not return true until the user has released the mouse button and pressed it again.
*button* values are 0 for left button, 1 for right button, 2 for the middle button.

```csharp
using UnityEngine;
using System.Collections;

// Detects clicks from the mouse and prints a message
// depending on the click detected.

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        if (Input.GetMouseButtonDown(0))
            Debug.Log("Pressed left-click.");

        if (Input.GetMouseButtonDown(1))
            Debug.Log("Pressed right-click.");

        if (Input.GetMouseButtonDown(2))
            Debug.Log("Pressed middle-click.");
    }
}
```
