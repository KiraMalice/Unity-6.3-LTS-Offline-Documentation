---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelHit-forwardSlip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelHit-forwardSlip.html"
source_sha256: b9978aedbb453cbad49e5c70169750204bd640df8974561a92342e615314426e
---

# [WheelHit](WheelHit.md).forwardSlip

## Declaration

```csharp
public float forwardSlip;
```

### Description

Tire slip in the rolling direction. Acceleration slip is negative, braking slip is positive.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints "braking slip!" when tire slips badly.
    void FixedUpdate()
    {
        WheelHit hit = new WheelHit();
        WheelCollider wheel = GetComponent<WheelCollider>();
        if (wheel.GetGroundHit(out hit))
        {
            if (hit.forwardSlip > 0.5)
                print("braking slip!");
        }
    }
}
```
