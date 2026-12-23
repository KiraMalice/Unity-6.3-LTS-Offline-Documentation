---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.InterpolateBodies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.InterpolateBodies.html"
source_sha256: 77b33a6b5edf88f464529b26a101f5da2cdd424b5c058bae553c9c7281826b69
---

# [PhysicsScene](PhysicsScene.md).InterpolateBodies

## Declaration

```csharp
public void InterpolateBodies();
```

### Description

Interpolates Rigidbodies in this [PhysicsScene](PhysicsScene.md).

Interpolates all Rigidbodies in this [PhysicsScene](PhysicsScene.md) with [Rigidbody.interpolation](Rigidbody-interpolation.md) set to either [RigidbodyInterpolation.Interpolate](RigidbodyInterpolation.Interpolate.md) or [RigidbodyInterpolation.Extrapolate](RigidbodyInterpolation.Extrapolate.md) with the current [Time.time](Time-time.md) value.  
  
This method is called automatically for the default [PhysicsScene](PhysicsScene.md) and therefore any manual calls on the [Physics.defaultPhysicsScene](Physics-defaultPhysicsScene.md) will fail.  
  
Additional resources: [PhysicsScene.Simulate](PhysicsScene.Simulate.md), [PhysicsScene.ResetInterpolationPoses](PhysicsScene.ResetInterpolationPoses.md).

```csharp
using UnityEngine;

public class SimpleSimulator : MonoBehaviour
{
    private PhysicsScene m_PhysicsScene;

    private void Update()
    {
        m_PhysicsScene.InterpolateBodies();
    }

    private void FixedUpdate()
    {
        m_PhysicsScene.ResetInterpolationPoses();
        m_PhysicsScene.Simulate(Time.fixedDeltaTime);
    }
}
```

Simulates and interpolates a non-default [PhysicsScene](PhysicsScene.md).
