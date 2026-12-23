---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.CustomSampler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.CustomSampler.html"
source_sha256: 89cc979252664a08e3c39d3e0adce4d0cfa5452fde82d6102a4e6d60a2ae8d9f
---

# CustomSampler

class in
UnityEngine.Profiling

/

Inherits from:[Profiling.Sampler](Profiling.Sampler.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Custom CPU Profiler label used for profiling arbitrary code blocks.

Use CustomSampler to measure execution time of script code blocks. Produced information is displayed in the [CPU Profiler](../Manual/ProfilerCPU.md) and can be captured with [Recorder](Profiling.Recorder.md).  
Using CustomSampler is more efficient than using [Profiler.BeginSample](Profiling.Profiler.BeginSample.md) to profile your code. This is because CustomSamplers that have been created in advance have very low [Begin](Profiling.CustomSampler.Begin.md) call overhead compared to [Profiler.BeginSample](Profiling.Profiler.BeginSample.md).

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    CustomSampler sampler;
    void Start()
    {
        sampler = CustomSampler.Create("MyCustomSampler");
    }

    void Update()
    {
        sampler.Begin();
        // do something that takes a lot of time
        sampler.End();
    }
}
```

CustomSampler.Begin is conditionally compiled away using ConditionalAttribute.
Thus it will have zero overhead, when it is deployed in non-Development Build.  
  
Additional resources: [Sampler](Profiling.Sampler.md), [CustomSampler.Create](Profiling.CustomSampler.Create.md), [CustomSampler.Begin](Profiling.CustomSampler.Begin.md).

### Public Methods

| Method | Description |
| --- | --- |
| [Begin](Profiling.CustomSampler.Begin.md) | Begin profiling a piece of code with a custom label defined by this instance of CustomSampler. |
| [End](Profiling.CustomSampler.End.md) | End profiling a piece of code with a custom label. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Profiling.CustomSampler.Create.md) | Creates a new CustomSampler for profiling parts of your code. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [isValid](Profiling.Sampler-isValid.md) | Returns true if Sampler is valid. (Read Only) |
| [name](Profiling.Sampler-name.md) | Sampler name. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [GetRecorder](Profiling.Sampler.GetRecorder.md) | Returns Recorder associated with the Sampler. |

### Static Methods

| Method | Description |
| --- | --- |
| [Get](Profiling.Sampler.Get.md) | Returns Sampler object for the specific CPU Profiler label. |
| [GetNames](Profiling.Sampler.GetNames.md) | Returns number and names of all registered Profiler labels. |
