---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-touches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-touches.html"
source_sha256: d27c6ed119e068666139ee685fc607e3726c972a9e8f2757cfc836b115a34a37
---

# [Input](Input.md).touches

## Declaration

```csharp
public static Touch[] touches;
```

### Description

Returns list of objects representing status of all touches during last frame. (Read Only) (Allocates temporary variables).

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
Each entry represents a status of a finger touching the screen.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints number of fingers touching the screen
    void Update()
    {
        var fingerCount = 0;
        foreach (Touch touch in Input.touches)
        {
            if (touch.phase != TouchPhase.Ended && touch.phase != TouchPhase.Canceled)
            {
                fingerCount++;
            }
        }
        if (fingerCount > 0)
        {
            print("User has " + fingerCount + " finger(s) touching the screen");
        }
    }
}
```
