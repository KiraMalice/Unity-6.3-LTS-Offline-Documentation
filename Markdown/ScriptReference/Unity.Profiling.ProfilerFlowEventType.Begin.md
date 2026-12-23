---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerFlowEventType.Begin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerFlowEventType.Begin.html"
source_sha256: 0fa150101a08d081297fef8ff92073df9ca8ac3537c6c83fe02cb3cc44356232
---

# [ProfilerFlowEventType](Unity.Profiling.ProfilerFlowEventType.md).Begin

## Declaration

```csharp

```

### Description

Use for the flow start point.

The *Begin* flow event type marks up the profiler sample as a flow start point. The new flow identifier is generated for the *Begin* event.
Use it to track all profiler samples which belong to the same flow. [Next](Unity.Profiling.ProfilerFlowEventType.Next.md) denotes the next point of the flow and [End](Unity.Profiling.ProfilerFlowEventType.End.md) denotes the flow termination.
Flow identifier starts from 1 and is incremented by 1 for each new *Begin*.  
  
An example of a flow start point is job scheduling. For instance, [IJobExtensions.Schedule](Unity.Jobs.IJobExtensions.Schedule.md) generates an implicit [Begin](Unity.Profiling.ProfilerFlowEventType.Begin.md) Profiler flow event and [IJob.Execute](Unity.Jobs.IJob.Execute.md) generates an implicit [Next](Unity.Profiling.ProfilerFlowEventType.Next.md) event.

```csharp
using System;
using System.Threading;
using Unity.Profiling;
using Unity.Profiling.LowLevel;
using Unity.Profiling.LowLevel.Unsafe;

public class Example
{
    static readonly ProfilerMarker k_ScheduleTasksMarker = new ProfilerMarker("Schedule Task");
    static readonly ProfilerMarker k_TaskMarker = new ProfilerMarker("Task");

    static void EmitFlowEventAndChainThread(uint flowId)
    {
        // Mark the next k_TaskMarker as a beginning of the flow
        ProfilerUnsafeUtility.FlowEvent(flowId, ProfilerFlowEventType.Next);
        using (k_TaskMarker.Auto())
        {
            // Do work
        }
    }

    static void ScheduleTask()
    {
        using (k_ScheduleTasksMarker.Auto())
        {
            var flowId = ProfilerUnsafeUtility.CreateFlow(ProfilerUnsafeUtility.CategoryScripts);
            // Mark the parent k_ScheduleTasksMarker as a beginning of the flow
            ProfilerUnsafeUtility.FlowEvent(flowId, ProfilerFlowEventType.Begin);
            var thread = new Thread(() => EmitFlowEventAndChainThread(flowId));
            thread.Start();
        }
    }
}
```

Additional resources: [ProfilerUnsafeUtility.FlowEvent](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.FlowEvent.md).
