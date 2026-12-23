---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.FlowEvent.FlowId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.FlowEvent.FlowId.html"
source_sha256: de6ff2db09ac4419e268d81bda0fa31d0aef5f9372ef0acc217356e8faaa4707
---

# [RawFrameDataView.FlowEvent](Profiling.RawFrameDataView.FlowEvent.md).FlowId

## Declaration

```csharp
public uint FlowId;
```

### Description

Flow identifier.

Use to track all profiler samples which belongs to the same logical flow.
Flow identifier is a global counter. It starts from 1 and is incremented by 1 for each new [ProfilerFlowEventType.Begin](Unity.Profiling.ProfilerFlowEventType.Begin.md) event.
