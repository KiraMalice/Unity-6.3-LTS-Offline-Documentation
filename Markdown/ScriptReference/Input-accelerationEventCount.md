---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-accelerationEventCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-accelerationEventCount.html"
source_sha256: af0855e3e2865a997cf5ed3f14c55d315cd2e7927470a036dddc9eed19d16164
---

# [Input](Input.md).accelerationEventCount

## Declaration

```csharp
public static int accelerationEventCount;
```

### Description

Number of acceleration measurements which occurred during last frame.

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Check if we got any acceleration measurements during last frame

    void Update()
    {
        if (Input.accelerationEventCount > 0)
        {
            print("We got new acceleration measurements");
        }
    }
}
```
