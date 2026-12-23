---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerMarkerDataUnit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerMarkerDataUnit.html"
source_sha256: 29fc146549e0410cd42502bce3e83a595a580769d6f79125b52b1335aa92e2b0
---

# ProfilerMarkerDataUnit

enumeration

## Declaration

```csharp

```

### Description

Options for Profiler marker data unit types.

Use unit types to define how Unity visualizes a particular value in the Profiler. A unit type represents dimensionality. For example, a unit type for time is represented as seconds, and a unit type for data size is represented as bytes.

### Properties

| Property | Description |
| --- | --- |
| [Undefined](Unity.Profiling.ProfilerMarkerDataUnit.Undefined.md) | Use to display data value as string if ProfilerMarkerDataTypes.String16 or as a simple number without any unit abbreviations. Also use Undefined in combination with ProfilerMarkerDataTypes.Blob8 which won't be visualized. |
| [TimeNanoseconds](Unity.Profiling.ProfilerMarkerDataUnit.TimeNanoseconds.md) | Display data value as a time, specified in nanoseconds. |
| [Bytes](Unity.Profiling.ProfilerMarkerDataUnit.Bytes.md) | Display data value as a size, specified in bytes. |
| [Count](Unity.Profiling.ProfilerMarkerDataUnit.Count.md) | Display data value as a simple number without any unit abbreviations. |
| [Percent](Unity.Profiling.ProfilerMarkerDataUnit.Percent.md) | Display data value as a percentage value with % postfix. |
| [FrequencyHz](Unity.Profiling.ProfilerMarkerDataUnit.FrequencyHz.md) | Display data value as a frequency, specified in hertz. |
