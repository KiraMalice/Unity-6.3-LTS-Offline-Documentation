---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobProducerTypeAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Jobs.LowLevel.Unsafe.JobProducerTypeAttribute.html"
source_sha256: e3eb54c7a3a3b9ea3c408e1552600132597c537d031248deb42d94eab37e4851
---

# JobProducerTypeAttribute

class in
Unity.Jobs.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Indicates that a job interface's Execute method can be Burst compiled.

All job interface types must be marked with the JobProducerType. This is used to compile the Execute method by the Burst ASM inspector.

### Properties

| Property | Description |
| --- | --- |
| [ProducerType](Unity.Jobs.LowLevel.Unsafe.JobProducerTypeAttribute.ProducerType.md) | Contains the Execute static method which the job system invokes. |

### Constructors

| Constructor | Description |
| --- | --- |
| [JobProducerTypeAttribute](Unity.Jobs.LowLevel.Unsafe.JobProducerTypeAttribute-ctor.md) | Indicates which type is the JobProducerType. |
