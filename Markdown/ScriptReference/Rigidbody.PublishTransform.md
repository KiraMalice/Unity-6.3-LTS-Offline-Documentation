---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.PublishTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.PublishTransform.html"
source_sha256: 29260b5ddc062a01f1404d14b6066b013dbc9dd8574aa47fe3f03db3e0ea28a5
---

# [Rigidbody](Rigidbody.md).PublishTransform

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void PublishTransform();
```

### Description

Applies the [position](Rigidbody-position.md) and [rotation](Rigidbody-rotation.md) of the Rigidbody to the corresponding [Transform](Transform.md) component.

This is more efficient than setting [Transform.position](Transform-position.md) and [Transform.rotation](Transform-rotation.md) manually.  
  
Note: This method doesn't update the child Transforms. It should be called from the topmost Transform, down the hierarchy.

```csharp
using UnityEngine;

public class PositionTracker : MonoBehaviour
{
    private PhysicsScene m_SomeScene;
    private Rigidbody m_Rigidbody;

    public void SimulateTrajectory(float totalTime)
    {
        m_SomeScene.RunSimulationStages(0f, SimulationStage.PrepareSimulation);

        for (int i = 0; i < totalTime / Time.fixedDeltaTime; i++)
            m_SomeScene.RunSimulationStages(Time.fixedDeltaTime, SimulationStage.RunSimulation);

        // Transform of the m_Rigidbody is still like it was at the start of the method
        m_Rigidbody.PublishTransform();
        // Transform of the m_Rigidbody is now up to date and can be accessed to see where the body ended up after simulating for "totalTime" seconds
    }
}
```

Simulate a [PhysicsScene](PhysicsScene.md) with a [Rigidbody](Rigidbody.md) and use [PublishTransform](Rigidbody.PublishTransform.md) to read the information from the physics system to the [Transform](Transform.md) component.
