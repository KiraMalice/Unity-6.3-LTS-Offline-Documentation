---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-anyKey.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-anyKey.html"
source_sha256: 67433c366eb2b212e4c6a4f1ccc020e30322106955fda80567b8efc7f2216646
---

# [Input](Input.md).anyKey

## Declaration

```csharp
public static bool anyKey;
```

### Description

Is any key or mouse button currently held down? (Read Only)

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detects if any key has been pressed.

    void Update()
    {
        if (Input.anyKey)
        {
            Debug.Log("A key or mouse click has been detected");
        }
    }
}
```
