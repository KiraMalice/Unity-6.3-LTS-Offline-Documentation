---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Jobs.IJobParallelForTransformExtensions.RunReadOnlyByRef.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Jobs.IJobParallelForTransformExtensions.RunReadOnlyByRef.html"
source_sha256: 5e253b8becc0deb934157940a8c251b283e53e9e15610a63127c286e1925f2d1
---

# [IJobParallelForTransformExtensions](Jobs.IJobParallelForTransformExtensions.md).RunReadOnlyByRef

## Declaration

```csharp
public static void RunReadOnlyByRef(ref T jobData,
Jobs.TransformAccessArray transforms);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transforms | The [TransformAccessArray](Jobs.TransformAccessArray.md) to run this job on. |
| jobData | The job to run. |

### Description

Runs an [IJobParallelForTransform](Jobs.IJobParallelForTransform.md) job immediately on the main thread, with read-only access to the transform data.

While this method is useful in development or test environments, it is typically a mistake to use it in production; it offers no real benefits over implementing the job code as a simple main-thread function call. To schedule a job to run asynchronously, use [IJobParallelForTransformExtensions.ScheduleReadOnlyByRef](Jobs.IJobParallelForTransformExtensions.ScheduleReadOnlyByRef.md).  
  
This method assumes the job only requires read-only access to the transform data, and skips any sorting or filtering of the input transforms which would otherwise be necessary for safety purposes. One important consequence is that any null, deleted, or invalid Transforms in the input [TransformAccessArray](Jobs.TransformAccessArray.md) will not be filtered out, and are still passed to worker threads for processing. Jobs that use this scheduling mode should therefore use [TransformAccess.isValid](Jobs.TransformAccess-isValid.md) to check whether a specific transform instance is valid before processing its data.  
  
This variant passes the job struct by reference instead of by value, which can be faster than [IJobParallelForTransformExtensions.RunReadOnly](Jobs.IJobParallelForTransformExtensions.RunReadOnly.md) for larger job structs. Note that worker threads always operate on a local copy of the job struct.
