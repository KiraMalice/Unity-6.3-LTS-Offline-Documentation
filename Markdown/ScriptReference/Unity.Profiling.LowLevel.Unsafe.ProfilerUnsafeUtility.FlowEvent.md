---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.FlowEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.FlowEvent.html"
source_sha256: c69ba640171861e0151437307fc9ded733f361d5d19667fec738fda40544a70c
---

# [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).FlowEvent

## Declaration

```csharp
public static void FlowEvent(uint flowId,
Unity.Profiling.ProfilerFlowEventType flowEventType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flowId | Profiler flow identifier. |
| flowEventType | Flow event type. |

### Description

Add flow event to a Profiler sample.

Use Profiler flow events to highlight the dependencies between task execution on different threads.  
  
Flow event works in conjunction with [ProfilerMarker](Unity.Profiling.ProfilerMarker.md).

```csharp
using System;
using System.Threading;
using Unity.Profiling;
using Unity.Profiling.LowLevel;
using Unity.Profiling.LowLevel.Unsafe;

public class Example
{
    public const int k_NumberOfTasks = 4;

    static readonly ProfilerMarker k_ScheduleParallelTasksMarker = new ProfilerMarker("Schedule Parallel Tasks");
    static readonly ProfilerMarker k_ParallelTaskMarker = new ProfilerMarker("Parallel Task");
    static readonly ProfilerMarker k_TaskSyncMarker = new ProfilerMarker("Sync Task");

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
        uint flowId;
        var threads = new Thread[k_NumberOfTasks];
        using (k_ScheduleParallelTasksMarker.Auto())
        {
            flowId = ProfilerUnsafeUtility.CreateFlow(ProfilerUnsafeUtility.CategoryScripts);
            // Mark the parent k_ScheduleParallelTasksMarker as a beginning of the flow
            ProfilerUnsafeUtility.FlowEvent(flowId, ProfilerFlowEventType.Begin);
            for (var i = 0; i < k_NumberOfTasks; ++i)
            {
                var thread = new Thread(() => EmitFlowEventAndChainThread(flowId));
                thread.Start();
                threads[i] = thread;
            }
        }

        using (k_TaskSyncMarker.Auto())
        {
            // Mark the parent k_TaskSyncMarker as a beginning of the flow
            ProfilerUnsafeUtility.FlowEvent(flowId, ProfilerFlowEventType.End);
            for (var i = 0; i < k_NumberOfTasks; ++i)
                threads[i].Join();
        }
    }
}
```

You must use `FlowEvent` together with a [ProfilerMarker](Unity.Profiling.ProfilerMarker.md).  
  
To mark the sample as a beginning or end of a flow, use `FlowEvent` with [ProfilerFlowEventType.Begin](Unity.Profiling.ProfilerFlowEventType.Begin.md) and [ProfilerFlowEventType.End](Unity.Profiling.ProfilerFlowEventType.End.md) events within a scope that is instrumented with [ProfilerMarker.Begin](Unity.Profiling.ProfilerMarker.Begin.md) and [ProfilerMarker.End](Unity.Profiling.ProfilerMarker.End.md), or within the `using` scope of [ProfilerMarker.Auto](Unity.Profiling.ProfilerMarker.Auto.md).  
  
  
To mark the sample as a flow continuation point, use `FlowEvent` with [ProfilerFlowEventType.Next](Unity.Profiling.ProfilerFlowEventType.Next.md) and [ProfilerFlowEventType.ParallelNext](Unity.Profiling.ProfilerFlowEventType.ParallelNext.md) before a call to [ProfilerMarker.Begin](Unity.Profiling.ProfilerMarker.Begin.md) or [ProfilerMarker.Auto](Unity.Profiling.ProfilerMarker.Auto.md).  
  
**Note:**
Unity Job System automatically marks up job scheduling, execution and wait points.  
  
Additional resources: [CreateFlow](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CreateFlow.md), [CPU Usage Profiler module](../Manual/ProfilerCPU.md).
