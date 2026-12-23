---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelFrictionCurve-stiffness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelFrictionCurve-stiffness.html"
source_sha256: 4bb5b9a59d5b38d075a0e92f138cf72a25e0d2b30c06ea373964d86c2056f56d
---

# [WheelFrictionCurve](WheelFrictionCurve.md).stiffness

## Declaration

```csharp
public float stiffness;
```

### Description

Multiplier for the [extremumValue](WheelFrictionCurve-extremumValue.md) and [asymptoteValue](WheelFrictionCurve-asymptoteValue.md) values (default 1).

Changes the stiffness of the friction. Setting this to zero
will completely disable all friction from the wheel.  
  
Usually you modify `stiffness` to simulate various ground materials (e.g. lower the stiffness
when driving on grass).
Additional resources: [WheelCollider.GetGroundHit](WheelCollider.GetGroundHit.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public WheelCollider wheel;

    void Start()
    {
        wheel = GetComponent<WheelCollider>();
    }

    // When attached to the WheelCollider, modifies tire friction based on
    // static friction of the ground material.
    void FixedUpdate()
    {
        WheelHit hit;
        if (wheel.GetGroundHit(out hit))
        {
            WheelFrictionCurve fFriction = wheel.forwardFriction;
            fFriction.stiffness = hit.collider.material.staticFriction;
            wheel.forwardFriction = fFriction;
            WheelFrictionCurve sFriction = wheel.sidewaysFriction;
            sFriction.stiffness = hit.collider.material.staticFriction;
            wheel.sidewaysFriction = sFriction;
        }
    }
}
```
