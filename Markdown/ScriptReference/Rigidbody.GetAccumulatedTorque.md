---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.GetAccumulatedTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.GetAccumulatedTorque.html"
source_sha256: 5de4cb9d242c1f172adb096e94be776a0656b7a7de60bab2443a035d6152b95c
---

# [Rigidbody](Rigidbody.md).GetAccumulatedTorque

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Vector3 GetAccumulatedTorque(float step = Time.fixedDeltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| step | The timestep of the next physics simulation. |

### Returns

**Vector3**
Accumulated torque expressed in [ForceMode.Force](ForceMode.Force.md).

### Description

Returns the torque that the [Rigidbody](Rigidbody.md) has accumulated before the simulation step.

The accumulated torque is reset during each physics simulation step.

```csharp
using UnityEngine;

public class AddTorqueScript : MonoBehaviour
{
    private Rigidbody rigidbody;

    void Start()
    {
        rigidbody = GetComponent<Rigidbody>();
        rigidbody.useGravity = false;
    }

    private void FixedUpdate()
    {
        rigidbody.AddTorque(Vector3.right * 10f, ForceMode.Impulse);
        var accumulatedTorque = rigidbody.GetAccumulatedTorque();
        rigidbody.AddTorque(accumulatedTorque * -1f, ForceMode.Force);
    }
}
```

In this example, the angular velocity of the Rigidbody is 0.
