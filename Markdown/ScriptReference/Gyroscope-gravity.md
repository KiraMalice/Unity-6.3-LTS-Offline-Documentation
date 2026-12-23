---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gyroscope-gravity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gyroscope-gravity.html"
source_sha256: 2c806c905d17c9ff62cb91eb7eb9da04d3b2a2535f809305aa80a2503ae46598
---

# [Gyroscope](Gyroscope.md).gravity

## Declaration

```csharp
public Vector3 gravity;
```

### Description

Returns the gravity acceleration vector expressed in the device's reference frame.

This property returns [Vector3.zero](Vector3-zero.md) until the device delivers its first motion sample after the gyroscope is enabled. Read the gravity vector on a later frame, after the sensor has produced data.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    float movementScale;

    void Start()
    {
        Input.gyro.enabled = true;
    }

    void Update()
    {
        // A "spirit level" - the dot product of the gravity and the Y axis (ie, Vector3.up)
        // is a measure of how far the device is from level on that axis (it will be zero
        // if the device is perfectly level). This value can be used to position an object
        // to act as the "bubble".
        Vector3 pos = transform.position;
        pos.y = Vector3.Dot(Input.gyro.gravity, Vector3.up) * movementScale;
        transform.position = pos;
    }
}
```
