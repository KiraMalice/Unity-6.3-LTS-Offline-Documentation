---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.Simulate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.Simulate.html"
source_sha256: 6b7f3c975c12ae0f0e612c3f967348ff459365970c14263a2c76312198c0794f
---

# [PhysicsScene](PhysicsScene.md).Simulate

## Declaration

```csharp
public void Simulate(float step);
```

### Parameters

| Parameter | Description |
| --- | --- |
| step | The time to advance physics by. |

### Returns

**void**
Whether the simulation was run or not. Running the simulation during physics callbacks will always fail.

### Description

Simulate physics associated with this [PhysicsScene](PhysicsScene.md).

Calling this method causes the physics to be simulated over the specified `step` time. Only the physics associated with this [PhysicsScene](PhysicsScene.md) will be simulated. If this [PhysicsScene](PhysicsScene.md) is not the default physics Scene (see [Physics.defaultPhysicsScene](Physics-defaultPhysicsScene.md)) then it is associated with a specific [Scene](SceneManagement.Scene.md) and as such, only components added to that [Scene](SceneManagement.Scene.md) are affected when running the simulation.  
  
If you pass framerate-dependent step values (such as [Time.deltaTime](Time-deltaTime.md)) to the physics engine, your simulation will be less deterministic because of the unpredictable fluctuations in framerate that can arise. To achieve more deterministic physics results, you should pass a fixed step value to [PhysicsScene.Simulate](PhysicsScene.Simulate.md) every time you call it.  
  
You can call [PhysicsScene.Simulate](PhysicsScene.Simulate.md) in the Editor outside of play mode however caution is advised as this will cause the simulation to move GameObject that have a [Rigidbody](Rigidbody.md) component attached. When simulating in the Editor outside of play mode, a full simulation occurs for all physics components including [Rigidbody](Rigidbody.md), [Collider](Collider.md) and [Joint](Joint.md) including the generation of contacts however contacts are not reported via the standard script callbacks. This is a safety measure to prevent allowing callbacks to delete objects in the Scene which would not be an undoable operation.
Here is an example of a basic simulation that implements what's being done in the automatic simulation mode.

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class MultiScenePhysics : MonoBehaviour
{
    private Scene extraScene;

    public void Start()
    {
        // First create an extra scene with local physics
        extraScene = SceneManager.CreateScene("Scene", new CreateSceneParameters(LocalPhysicsMode.Physics3D));

        // Mark the scene active, so that all the new GameObjects end up in the newly created scene
        SceneManager.SetActiveScene(extraScene);

        PopulateExtraSceneWithObjects();
    }

    public void FixedUpdate()
    {
        // All of the non-default physics scenes need to be simulated manually
        var physicsScene = extraScene.GetPhysicsScene();
        physicsScene.Simulate(Time.fixedDeltaTime);
    }

    public void PopulateExtraSceneWithObjects()
    {
        // Create GameObjects for physics simulation
        var sphere = GameObject.CreatePrimitive(PrimitiveType.Sphere);
        sphere.AddComponent<Rigidbody>();
        sphere.transform.position = Vector3.up * 4;
    }
}
```

Additional resources: [Physics.Simulate](Physics.Simulate.md).
