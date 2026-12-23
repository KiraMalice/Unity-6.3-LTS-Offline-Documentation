---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerFlowEventType.Next.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerFlowEventType.Next.html"
source_sha256: 7f150da0826a1bbcd35bf7534f6f6d9520eb1a556d4e85682e599efd0821920a
---

# [ProfilerFlowEventType](Unity.Profiling.ProfilerFlowEventType.md).Next

## Declaration

```csharp

```

### Description

Use for the flow continuation point.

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
