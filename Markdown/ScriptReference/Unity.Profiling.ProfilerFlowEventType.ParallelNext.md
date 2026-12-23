---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerFlowEventType.ParallelNext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerFlowEventType.ParallelNext.html"
source_sha256: 5a75d6dea25796f5fbc724c9329a561755ca0e15e8706cc8217519a5579dc792
---

# [ProfilerFlowEventType](Unity.Profiling.ProfilerFlowEventType.md).ParallelNext

## Declaration

```csharp

```

### Description

Use for the parallel flow continuation point.

All parallel flow instances are equivalent and connected to the same [Begin](Unity.Profiling.ProfilerFlowEventType.Begin.md) or [Next](Unity.Profiling.ProfilerFlowEventType.Next.md) events that happened previously.
An example of a flow start point is job scheduling. For instance, [IJobParallelForExtensions.Schedule](Unity.Jobs.IJobParallelForExtensions.Schedule.md) generates an implicit [Begin](Unity.Profiling.ProfilerFlowEventType.Begin.md) Profiler flow event and [IJobParallelFor.Execute](Unity.Jobs.IJobParallelFor.Execute.md) generates an implicit [ParallelNext](Unity.Profiling.ProfilerFlowEventType.ParallelNext.md) event.

```csharp
using System;
using System.Threading;
using Unity.Profiling;
using Unity.Profiling.LowLevel;
using Unity.Profiling.LowLevel.Unsafe;

public class Example
{
    static readonly ProfilerMarker k_ScheduleParallelTasksMarker = new ProfilerMarker("Schedule Parallel Tasks");
    static readonly ProfilerMarker k_ParallelTaskMarker = new ProfilerMarker("Parallel Task");

    static void EmitFlowEventAndChainThread(uint flowId)
    {
        // Mark the next k_ParallelTaskMarker as a beginning of the flow
        ProfilerUnsafeUtility.FlowEvent(flowId, ProfilerFlowEventType.ParallelNext);
        using (k_ParallelTaskMarker.Auto())
        {
            // Do work
        }
    }

    static void ScheduleParallelTask()
    {
        using (k_ScheduleParallelTasksMarker.Auto())
        {
            var flowId = ProfilerUnsafeUtility.CreateFlow(ProfilerUnsafeUtility.CategoryScripts);
            // Mark the parent k_ScheduleParallelTasksMarker as a beginning of the flow
            ProfilerUnsafeUtility.FlowEvent(flowId, ProfilerFlowEventType.Begin);
            var thread = new Thread(() => EmitFlowEventAndChainThread(flowId));
            thread.Start();
        }
    }
}
```

Additional resources: [ProfilerUnsafeUtility.FlowEvent](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.FlowEvent.md).
