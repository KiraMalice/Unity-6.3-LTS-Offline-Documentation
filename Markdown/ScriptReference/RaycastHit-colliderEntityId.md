---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit-colliderEntityId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit-colliderEntityId.html"
source_sha256: d61fc54f22ee5d8ea6f903e8f15328c539eb3c93617d9e0e1f04f2be8ea4d6d8
---

# [RaycastHit](RaycastHit.md).colliderEntityId

## Declaration

```csharp
public EntityId colliderEntityId;
```

### Description

EntityId of the [Collider](Collider.md) that was hit.

Provides a reference to the collider that was hit in a way that is accessible from jobs.
For more information on creating jobs see [Create Jobs](../Manual/JobSystemCreatingJobs.md).

```csharp
using Unity.Collections;
using Unity.Jobs;
using UnityEngine;

public class BatchExample : MonoBehaviour
{
    public struct CollisionJob : IJob
    {
        public EntityId colliderID;
        public NativeArray<RaycastHit> results;

        public void Execute()
        {
            // This is where we check what we collided with and do any appropriate actions
            // If you tried accessing RaycastHit.collider you would get an error
            if (colliderID == results[0].colliderEntityId)
                Debug.Log("Detected the a hit with the requested collider");
        }
    }
    void Start()
    {
        // We create the raycast command buffer and an array to store the RaycastHits
        NativeArray<RaycastCommand> commands = new NativeArray<RaycastCommand>(1, Allocator.TempJob);
        NativeArray<RaycastHit> results = new NativeArray<RaycastHit>(1, Allocator.TempJob);

        var boxCollider = new GameObject().AddComponent<BoxCollider>();

        // Create a new command for the buffer, pointing at the collider we created
        commands[0] = new RaycastCommand(Vector3.up * 2, Vector3.down);

        // Schedule the commands in the buffer and store results in the 'results' array
        var batchHandle = RaycastCommand.ScheduleBatch(commands, results, 1, 1);

        // This job is for doing something on the other thread when the collider of interest was hit
        var job = new CollisionJob();
        job.colliderID = boxCollider.GetEntityId();
        job.results = results;

        //Schedule the job to start after batchHandle has finished
        var jobHandle = job.Schedule(batchHandle);
        jobHandle.Complete();

        commands.Dispose();
        results.Dispose();
    }
}
```
