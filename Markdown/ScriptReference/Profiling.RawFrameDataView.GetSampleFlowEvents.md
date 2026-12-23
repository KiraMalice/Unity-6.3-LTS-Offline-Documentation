---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.RawFrameDataView.GetSampleFlowEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.RawFrameDataView.GetSampleFlowEvents.html"
source_sha256: 4b3a9176fb962ee688880c0182c460f3e02fe53028705c648388506cd4cb562e
---

# [RawFrameDataView](Profiling.RawFrameDataView.md).GetSampleFlowEvents

## Declaration

```csharp
public void GetSampleFlowEvents(int sampleIndex,
List<FlowEvent> outFlowEvents);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleIndex | Index of the Profiler sample. |
| outFlowEvents | Returns the list of profiler flow events for the sample in the current frame and thread. |

### Description

Gets the flow events that originate from the specific sample.
