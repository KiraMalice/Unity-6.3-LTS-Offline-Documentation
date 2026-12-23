---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.GetAccelerationEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.GetAccelerationEvent.html"
source_sha256: 0916632b24634986eb6664e37ebc0a450f1654d74d72145342927709f4712ac6
---

# [Input](Input.md).GetAccelerationEvent

## Declaration

```csharp
public static AccelerationEvent GetAccelerationEvent(int index);
```

### Description

Returns specific acceleration measurement which occurred during last frame. (Does not allocate temporary variables).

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
        for (var i = 0; i < Input.accelerationEventCount; ++i)
        {
            AccelerationEvent accEvent = Input.GetAccelerationEvent(i);
            acceleration += accEvent.acceleration * accEvent.deltaTime;
        }
        print(acceleration);
    }
}
```
