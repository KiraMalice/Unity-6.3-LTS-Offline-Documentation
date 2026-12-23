---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorderOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorderOptions.html"
source_sha256: c47f715f3030092bf7a8388e6a7a44a95960520a9632ec278590304390b3bf13
---

# ProfilerRecorderOptions

enumeration

## Declaration

```csharp

```

### Description

ProfilerRecorder lifecycle and collection options.

### Properties

| Property | Description |
| --- | --- |
| [StartImmediately](Unity.Profiling.ProfilerRecorderOptions.StartImmediately.md) | Use to start data collection immediately upon ProfilerRecorder initialization. |
| [KeepAliveDuringDomainReload](Unity.Profiling.ProfilerRecorderOptions.KeepAliveDuringDomainReload.md) | Use to keep the ProfilerRecorder unmanaged instance running across a Unity domain reload. |
| [CollectOnlyOnCurrentThread](Unity.Profiling.ProfilerRecorderOptions.CollectOnlyOnCurrentThread.md) | Use to collect samples only on the thread ProfilerRecorder was initialized on. |
| [WrapAroundWhenCapacityReached](Unity.Profiling.ProfilerRecorderOptions.WrapAroundWhenCapacityReached.md) | Use to allow sample value overwrite when ProfilerRecorder capacity is exceeded. |
| [SumAllSamplesInFrame](Unity.Profiling.ProfilerRecorderOptions.SumAllSamplesInFrame.md) | Use to sum all samples within a frame and collect those as one sample per frame. |
| [GpuRecorder](Unity.Profiling.ProfilerRecorderOptions.GpuRecorder.md) | Use to indicate that ProfilerRecorder should collect GPU timing instead of CPU. |
| [Default](Unity.Profiling.ProfilerRecorderOptions.Default.md) | Default initialization options. Equivalent to (SumSamplesInFrame | WrapAroundWhenCapacityReached). |
