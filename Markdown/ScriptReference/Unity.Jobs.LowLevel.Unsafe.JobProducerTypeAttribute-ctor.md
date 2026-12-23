---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobProducerTypeAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobProducerTypeAttribute-ctor.html"
source_sha256: c706f15529333bbd138bebc8d65cb9099992327d9c0df5bfbb55e2a14e138546
---

# JobProducerTypeAttribute Constructor

## Declaration

```csharp
public JobProducerTypeAttribute(Type producerType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| producerType | The type containing a static `Execute` method which the job system invokes. |

### Description

Indicates which type is the JobProducerType.

The job system and the Burst compiler uses this attribute when determining how to instantiate custom job types.
