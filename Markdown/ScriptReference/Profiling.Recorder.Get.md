---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Recorder.Get.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Recorder.Get.html"
source_sha256: 80da91d2d3ce651fdb669d12ae91ce4015dcc942ecb30a80f0c5281604d4d061
---

# [Recorder](Profiling.Recorder.md).Get

## Declaration

```csharp
public static Profiling.Recorder Get(string samplerName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| samplerName | Sampler name. |

### Returns

**Recorder**
[Recorder](Profiling.Recorder.md) object for the specified Sampler.

### Description

Use this function to get a Recorder for the specific Profiler label.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    Recorder behaviourUpdateRecorder;
    void Start()
    {
        behaviourUpdateRecorder = Recorder.Get("BehaviourUpdate");
        behaviourUpdateRecorder.enabled = true;
    }

    void Update()
    {
        if (behaviourUpdateRecorder.isValid)
            Debug.Log("BehaviourUpdate time: " + behaviourUpdateRecorder.elapsedNanoseconds);
    }
}
```

Additional resources: [Sampler](Profiling.Sampler.md), [Sampler.GetRecorder](Profiling.Sampler.GetRecorder.md).
