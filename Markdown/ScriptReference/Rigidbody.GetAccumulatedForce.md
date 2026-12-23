---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.GetAccumulatedForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.GetAccumulatedForce.html"
source_sha256: 906cfb214a10369b7c112e619e84b530df40736f2a2d8ed002cf8a433192be88
---

# [Rigidbody](Rigidbody.md).GetAccumulatedForce

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Vector3 GetAccumulatedForce(float step = Time.fixedDeltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| step | The timestep of the next physics simulation. |

### Returns

**Vector3**
Accumulated force expressed in [ForceMode.Force](ForceMode.Force.md).

### Description

Returns the force that the [Rigidbody](Rigidbody.md) has accumulated before the simulation step.

The accumulated force is reset during each physics simulation step.

```csharp
using UnityEngine;

public class AddForceScript : MonoBehaviour
{
    private Rigidbody rigidbody;

    void Start()
    {
        rigidbody = GetComponent<Rigidbody>();
        rigidbody.useGravity = false;
    }

    private void FixedUpdate()
    {
        rigidbody.AddForce(Vector3.up * 10f, ForceMode.Impulse);
        var accumulatedForce = rigidbody.GetAccumulatedForce();
        rigidbody.AddForce(accumulatedForce * -1f, ForceMode.Force);
    }
}
```

In this example, the Rigidbody doesn't move.
