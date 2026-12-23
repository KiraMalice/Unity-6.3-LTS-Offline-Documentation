---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-anyKeyDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-anyKeyDown.html"
source_sha256: 7300debd3c27a16e0a2de4e5226bf63be2a232214265a12af3e29604796f60a1
---

# [Input](Input.md).anyKeyDown

## Declaration

```csharp
public static bool anyKeyDown;
```

### Description

Returns true the first frame the user hits any key or mouse button. (Read Only)

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
You should be polling this variable from the [MonoBehaviour.Update](MonoBehaviour.Update.md) function, since the state gets reset each frame.
It will not return true until the user has released all keys / buttons and pressed any key / buttons again.
This does not detect touches. For touches, use [Input.touchCount](Input-touchCount.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detects if any key has been pressed down.

    void Update()
    {
        if (Input.anyKeyDown)
        {
            Debug.Log("A key or mouse click has been detected");
        }
    }
}
```
