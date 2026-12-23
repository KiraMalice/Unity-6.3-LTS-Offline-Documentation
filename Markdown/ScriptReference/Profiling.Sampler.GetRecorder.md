---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Sampler.GetRecorder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Sampler.GetRecorder.html"
source_sha256: 51eea86867a53b7df68e9bfa1268f2f0188fd276b082e9e5b51f12ac7b519da2
---

# [Sampler](Profiling.Sampler.md).GetRecorder

## Declaration

```csharp
public Profiling.Recorder GetRecorder();
```

### Returns

**Recorder**
[Recorder](Profiling.Recorder.md) object associated with the Sampler.

### Description

Returns [Recorder](Profiling.Recorder.md) associated with the Sampler.

Each Sampler has only one recorder. Multiple calls to **GetRecorder** return references that control the same native Recorder object.
If Sampler object is invalid, it returns invalid Recorder object as well.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    Recorder behaviourUpdateRecorder;
    void Start()
    {
        var sampler = Sampler.Get("BehaviourUpdate");
        behaviourUpdateRecorder = sampler.GetRecorder();
        if (behaviourUpdateRecorder.isValid)
            behaviourUpdateRecorder.enabled = true;
    }

    void Update()
    {
        if (behaviourUpdateRecorder.isValid)
            Debug.Log("BehaviourUpdate time: " + behaviourUpdateRecorder.elapsedNanoseconds);
    }
}
```

**Note:** At the moment Samplers are available only in the Editor and Development Players. Use [Sampler.isValid](Profiling.Sampler-isValid.md) to verify if Sampler can be used to create a valid Recorder.  
  
Additional resources: [Sampler.isValid](Profiling.Sampler-isValid.md), [Recorder](Profiling.Recorder.md), [Recorder.isValid](Profiling.Recorder-isValid.md).
