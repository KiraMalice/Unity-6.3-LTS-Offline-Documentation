---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene2D.Simulate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene2D.Simulate.html"
source_sha256: cb6f483e3a74990eaab4759e09642387fb1a10d79e15f21611e412737b51e8cd
---

# [PhysicsScene2D](PhysicsScene2D.md).Simulate

## Declaration

```csharp
public bool Simulate(float deltaTime,
int simulationLayers = Physics2D.AllLayers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deltaTime | The time to advance physics by. |
| simulationLayers | The [Rigidbody2D](Rigidbody2D.md) and [Collider2D](Collider2D.md) layers to simulate. |

### Returns

**bool**
Whether the simulation was run or not. Running the simulation during physics callbacks will always fail.

### Description

Simulate physics associated with this [PhysicsScene](PhysicsScene.md).

Calling [PhysicsScene2D.Simulate](PhysicsScene2D.Simulate.md) will perform a single simulation step, simulating physics over the specified `step` time.  
  
By default, [All Layers](Physics2D.AllLayers.md) are simulated, however if you specify layers then only the [Rigidbody2D](Rigidbody2D.md) will be simulated. Along with this, only contacts for [Collider2D](Collider2D.md) on the specified layer(s) will be handled. Finally, only [joints](Joint2D.md) or [effectors](Effector2D.md) on the specified layer(s) will be handled.  
  
You can call [PhysicsScene2D.Simulate](PhysicsScene2D.Simulate.md) in the Editor outside of play mode, however caution is advised as this will cause the simulation to move GameObjects that have an attached [Rigidbody2D](Rigidbody2D.md) component. When simulating in the Editor outside of play mode, a full simulation occurs for all physics components including [Rigidbody2D](Rigidbody2D.md), [Collider2D](Collider2D.md), [Joint2D](Joint2D.md) and [Effector2D](Effector2D.md), and contacts are generated. However, contacts are not reported via the standard script callbacks. This is a safety measure to prevent callbacks from deleting objects in the Scene, which is not an undoable operation.  
  
**NOTE:** Calling [Physics2D.Simulate](Physics2D.Simulate.md) does not cause Unity to call FixedUpdate. Unity still calls [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) at the rate defined by [Time.fixedDeltaTime](Time-fixedDeltaTime.md) whether automatic simulation is on or off, and regardless of when you call Physics2D.Simulate. Also, if you pass framerate-dependent step values (such as [Time.deltaTime](Time-deltaTime.md)) to the physics engine, your simulation will be less deterministic because of the unpredictable fluctuations in framerate that can arise. To achieve more deterministic physics results, you should pass a fixed step value to Physics2D.Simulate every time you call it.  
  
Additional resources: [Physics2D.simulationMode](Physics2D-simulationMode.md) and [Physics2D.Simulate](Physics2D.Simulate.md).  
  
Here is an example of a basic simulation that implements what's being done in the automatic simulation mode.

```csharp
using UnityEngine;

public class BasicSimulation : MonoBehaviour
{
    public PhysicsScene physicsScene;
    private float timer;

    void Update()
    {
        if (!physicsScene.IsValid())
            return; // do nothing if the physics Scene is not valid.

        timer += Time.deltaTime;

        // Catch up with the game time.
        // Advance the physics simulation in portions of Time.fixedDeltaTime
        // Note that generally, we don't want to pass variable delta to Simulate as that leads to unstable results.
        while (timer >= Time.fixedDeltaTime)
        {
            timer -= Time.fixedDeltaTime;
            physicsScene.Simulate(Time.fixedDeltaTime);
        }

        // Here you can access the transforms state right after the simulation, if needed...
    }
}
```
