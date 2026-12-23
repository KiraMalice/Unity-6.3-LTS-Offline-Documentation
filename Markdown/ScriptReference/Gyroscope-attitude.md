---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gyroscope-attitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gyroscope-attitude.html"
source_sha256: 84dab689db1326ce7408a2497c5338a978a60a89d6096d12be490f568aa0c3d8
---

# [Gyroscope](Gyroscope.md).attitude

## Declaration

```csharp
public Quaternion attitude;
```

### Description

Returns the attitude (ie, orientation in space) of the device.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Rotate the object to match the device's orientation
    // in space.
    void Update()
    {
        transform.rotation = Input.gyro.attitude;
    }
}
```
