---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.BatchQueryJob_2-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.BatchQueryJob_2-ctor.html"
source_sha256: 2980c7a8028b31ec0557a19da84144275a5d54e672c141e5a2292a52ebc1b5c0
---

# [BatchQueryJob<T0,T1>](Unity.Jobs.LowLevel.Unsafe.BatchQueryJob_2.md).BatchQueryJob(NativeArray<CommandT> commands, NativeArray<ResultT> results)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| commands | A [NativeArray<T0>](Unity.Collections.NativeArray_1.md) that contains the commands to execute during a batch. The job that executes the query only reads from this native array, and doesn't write to it. |
| results | A [NativeArray<T0>](Unity.Collections.NativeArray_1.md) to contain the results from the commands. The job that executes the query writes to this native array. |

### Description

Initializes and returns an instance of [BatchQueryJob<T0,T1>](Unity.Jobs.LowLevel.Unsafe.BatchQueryJob_2.md).
