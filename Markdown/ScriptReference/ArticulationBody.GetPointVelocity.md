---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetPointVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetPointVelocity.html"
source_sha256: 63b207085ccf2d213620abe82d23f26fb0a6ad06c017fa2bda909f7e30f15a2e
---

# [ArticulationBody](ArticulationBody.md).GetPointVelocity

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public Vector3 GetPointVelocity(Vector3 worldPoint);
```

### Description

Gets the velocity of the articulation body at the specified `worldPoint` in global space.

GetPointVelocity takes the angularVelocity of the articulation body into account when calculating the velocity.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public ArticulationBody ab;

    void Start()
    {
        ab = GetComponent<ArticulationBody>();
    }

    // Get the velocity of a wheel, specified by its position in local space.
    Vector3 CalcWheelVelocity(Vector3 localWheelPos)
    {
        return ab.GetPointVelocity(transform.TransformPoint(localWheelPos));
    }
}
```
