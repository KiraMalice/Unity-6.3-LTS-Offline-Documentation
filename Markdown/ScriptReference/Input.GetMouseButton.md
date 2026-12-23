---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetMouseButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetMouseButton.html"
source_sha256: 1f8f810be1cc984e52340cf0d11ccc7e902cead084d336de514ea856ff257f5b
---

# [Input](Input.md).GetMouseButton

## Declaration

```csharp
public static bool GetMouseButton(int button);
```

### Description

Returns whether the given mouse button is held down.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
The *button* values are: 0 for the left button, 1 for the right button, 2 for the middle button. The return is `true` when the mouse button is pressed down, and `false` when released.

```csharp
using UnityEngine;
using System.Collections;

// Detects clicks from the mouse and prints a message
// depending on the click detected.

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        if (Input.GetMouseButton(0))
        {
            Debug.Log("The left mouse button is being held down.");
        }

        if (Input.GetMouseButton(1))
        {
            Debug.Log("The right mouse button is being held down.");
        }

        if (Input.GetMouseButton(2))
        {
            Debug.Log("The middle mouse button is being held down.");
        }
    }
}
```
