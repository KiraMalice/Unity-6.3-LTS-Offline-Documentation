---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-accelerationEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-accelerationEvents.html"
source_sha256: 3e60d6711b4808ecd9a2a0fb753dfd48e29378dd8cb884cd02627adc728be70c
---

# [Input](Input.md).accelerationEvents

## Declaration

```csharp
public static AccelerationEvent[] accelerationEvents;
```

### Description

Returns list of acceleration measurements which occurred during the last frame. (Read Only) (Allocates temporary variables).

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Calculates weighted sum of acceleration measurements which occurred during the last frame
    // Might be handy if you want to get more precise measurements

    void Update()
    {
        Vector3 acceleration = Vector3.zero;
        foreach (AccelerationEvent accEvent in Input.accelerationEvents)
        {
            acceleration += accEvent.acceleration * accEvent.deltaTime;
        }
        print(acceleration);
    }
}
```
