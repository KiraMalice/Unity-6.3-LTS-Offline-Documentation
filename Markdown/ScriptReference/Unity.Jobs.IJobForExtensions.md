---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.IJobForExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.IJobForExtensions.html"
source_sha256: 7f6e680dd1b2e8266df836d7c05f4ca334a34c6ec5fa7eba5241228ad020299a
---

# IJobForExtensions

class in
Unity.Jobs

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Contains extension methods for jobs implementing the [IJobFor](Unity.Jobs.IJobFor.md) interface.

The methods in this extension class add an instance of a job to the work queue, while [IJobFor.Execute](Unity.Jobs.IJobFor.Execute.md) defines how to perform an asynchronous task. Use [IJobForExtensions.ScheduleByRef](Unity.Jobs.IJobForExtensions.ScheduleByRef.md) to request asynchronous execution, or [IJobForExtensions.RunByRef](Unity.Jobs.IJobForExtensions.RunByRef.md) to execute the job immediately on the main thread.  
  
Additional resources: [IJobFor](Unity.Jobs.IJobFor.md).

```csharp
struct ApplyVelocityJobFor : IJobFor
{
    // Jobs declare all data that will be accessed in the job
    // By declaring it as read only, multiple jobs are allowed to access the data in parallel
    [ReadOnly]
    public NativeArray<Vector3> velocity;

    // By default containers are assumed to be read & write
    public NativeArray<Vector3> position;

    // Delta time must be copied to the job since jobs generally don't have concept of a frame.
    // The main thread waits for the job same frame or next frame, but the job should do work deterministically
    // independent on when the job happens to run on the worker threads.
    public float deltaTime;

    // The code actually running on the job
    public void Execute(int i)
    {
        // Move the positions based on delta time and velocity
        position[i] = position[i] + velocity[i] * deltaTime;
    }
}

public void ApplyVelocity_For(bool scheduleParallel)
{
    var position = new NativeArray<Vector3>(500, Allocator.Persistent);

    var velocity = new NativeArray<Vector3>(500, Allocator.Persistent);
    for (var i = 0; i < velocity.Length; i++)
        velocity[i] = new Vector3(0, 10, 0);

    // Initialize the job data
    var job = new ApplyVelocityJobFor()
    {
        deltaTime = Time.deltaTime,
        position = position,
        velocity = velocity
    };

    // If this job required a previous job to complete before it could safely begin execution,
    // we'd use its handle here. For this simple case, there are no job dependencies,
    // so a default JobHandle is sufficient.
    JobHandle dependencyJobHandle = default;

    JobHandle velocityJobHandle = default;
    if (scheduleParallel)
    {
        // Schedule job to run on multiple worker threads, attempting to distribute work items evenly between them.
        // First parameter is how many for-each iterations to perform.
        // The second parameter is the batch size,
        //   essentially the no-overhead innerloop that just invokes Execute(i) in a loop.
        //   When there is a lot of work in each iteration then a value of 1 can be sensible.
        //   When there is very little work values of 32 or 64 can make sense.
        // The third parameter is a JobHandle to use for this job's dependencies.
        //   Dependencies are used to ensure that a job executes on worker threads after
        //   the dependency has completed execution.
        velocityJobHandle = job.ScheduleParallelByRef(position.Length,
            64, dependencyJobHandle);
    }
    else
    {
        // Schedule job to run at a later point, processing all elements on a single worker thread.
        // First parameter is how many for-each iterations to perform.
        // The second parameter is a JobHandle to use for this job's dependencies.
        //   Dependencies are used to ensure that a job executes on worker threads after the dependency has completed execution.
        //   In this case we don't need our job to depend on anything so we can use a default one.
        velocityJobHandle = job.ScheduleByRef(position.Length, dependencyJobHandle);
    }


    // Ensure the job has completed.
    // It is not recommended to Complete a job immediately,
    // since that reduces the chance of having other jobs run in parallel with this one.
    // You optimally want to schedule a job early in a frame and then wait for it later in the frame.
    // Ideally this job's JobHandle would be passed as a dependency to another job that consumes the
    // output of this one. If the output of this job must be read from the main thread, you should call
    // Complete() on this job handle just before reading it.
    velocityJobHandle.Complete();

    // Once the job is complete, the expected processing should have occurred.
    for (var i = 0; i < velocity.Length; i++)
        Assert.AreEqual(Time.deltaTime * velocity[i].y, position[i].y);

    // Native arrays must be disposed manually.
    position.Dispose();
    velocity.Dispose();
}
.
```

### Static Methods

| Method | Description |
| --- | --- |
| [EarlyJobInit](Unity.Jobs.IJobForExtensions.EarlyJobInit.md) | Gathers and caches reflection data for the internal job system's managed bindings. |
| [Run](Unity.Jobs.IJobForExtensions.Run.md) | Performs the job's Execute method immediately on the same thread. |
| [RunByRef](Unity.Jobs.IJobForExtensions.RunByRef.md) | Performs the job's Execute method immediately on the same thread. |
| [Schedule](Unity.Jobs.IJobForExtensions.Schedule.md) | Schedules the job for execution on a worker thread. |
| [ScheduleByRef](Unity.Jobs.IJobForExtensions.ScheduleByRef.md) | Schedules the job for execution on a worker thread. |
| [ScheduleParallel](Unity.Jobs.IJobForExtensions.ScheduleParallel.md) | Schedules the job to execute concurrently on multiple worker threads. |
| [ScheduleParallelByRef](Unity.Jobs.IJobForExtensions.ScheduleParallelByRef.md) | Schedules the job to execute concurrently, distributing work across multiple worker threads. |
