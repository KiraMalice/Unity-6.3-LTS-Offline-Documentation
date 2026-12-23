---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetRelativePointVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetRelativePointVelocity.html"
source_sha256: f4c3df3be2110d83ea8d698e872b2c2314240a772e206ad6e1b3925a8eacacfd
---

# [ArticulationBody](ArticulationBody.md).GetRelativePointVelocity

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public Vector3 GetRelativePointVelocity(Vector3 relativePoint);
```

### Description

The velocity relative to the articulation body at the point `relativePoint`.

Gets the velocity relative to the articulation body at the specified `relativePoint`.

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
    // This method assumes that the wheel is a child of the ArticulationBody, or that the wheel translates relative to the ArticulationBody.
    Vector3 CalcWheelVelocity(Vector3 localWheelPos)
    {
        return ab.GetRelativePointVelocity(localWheelPos);
    }
}
```
