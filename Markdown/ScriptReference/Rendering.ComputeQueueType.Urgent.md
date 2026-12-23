---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ComputeQueueType.Urgent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ComputeQueueType.Urgent.html"
source_sha256: ca5e982a9e011c8ace94ef894b0d6a818fcfe9f8b9b042572d6ec11c3b7d4063
---

# [ComputeQueueType](Rendering.ComputeQueueType.md).Urgent

## Declaration

```csharp

```

### Description

This queue type would be the choice for compute tasks requiring processing as soon as possible and would be prioritised over the graphics queue.

Note due to the way that Unity internally deferrs it's submission of command buffers to the GPU users should not expect compute shader dispatches sent to Urgent async compute queues to complete and be available on the CPU immediately. On some platforms it is possible for the OS to schedule GPU work that would take priority over urgent async compute tasks.
