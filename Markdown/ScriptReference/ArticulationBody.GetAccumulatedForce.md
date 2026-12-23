---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetAccumulatedForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetAccumulatedForce.html"
source_sha256: fb270eb433039cabd56efef2446352d561ca26d0f1ac71db87ec0ac7351eccef
---

# [ArticulationBody](ArticulationBody.md).GetAccumulatedForce

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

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

Returns the force that the [ArticulationBody](ArticulationBody.md) has accumulated before the simulation step.

The accumulated force is reset during each physics simulation step.

```csharp
using UnityEngine;

public class AddForceScript : MonoBehaviour
{
    private ArticulationBody articulationBody;

    void Start()
    {
        articulationBody = GetComponent<ArticulationBody>();
        articulationBody.useGravity = false;
    }

    private void FixedUpdate()
    {
        articulationBody.AddForce(Vector3.up * 10f, ForceMode.Impulse);
        var accumulatedForce = articulationBody.GetAccumulatedForce();
        articulationBody.AddForce(accumulatedForce * -1f, ForceMode.Force);
    }
}
```

In this example, the ArticulationBody doesn't move.
