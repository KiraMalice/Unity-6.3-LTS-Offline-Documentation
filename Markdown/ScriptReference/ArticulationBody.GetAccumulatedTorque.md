---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetAccumulatedTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetAccumulatedTorque.html"
source_sha256: 6da0a337cec4243947471a0bffa7f0b8b6db8028eafe2ab528cc1d55e666bd30
---

# [ArticulationBody](ArticulationBody.md).GetAccumulatedTorque

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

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

Returns the torque that the [ArticulationBody](ArticulationBody.md) has accumulated before the simulation step.

The accumulated torque is reset during each physics simulation step.

```csharp
using UnityEngine;

public class AddTorqueScript : MonoBehaviour
{
    private ArticulationBody articulationBody;

    void Start()
    {
        articulationBody = GetComponent<ArticulationBody>();
        articulationBody.useGravity = false;
    }

    private void FixedUpdate()
    {
        articulationBody.AddTorque(Vector3.right * 10f, ForceMode.Impulse);
        var accumulatedTorque = articulationBody.GetAccumulatedTorque();
        articulationBody.AddTorque(accumulatedTorque * -1f, ForceMode.Force);
    }
}
```

In this example, the angular velocity of the ArticulationBody is 0.
