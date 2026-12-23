---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Recorder-sampleBlockCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Recorder-sampleBlockCount.html"
source_sha256: af5256deadf675c89be34983ffbba5fc07bbb808ef88cca0c50e64d140b0ee55
---

# [Recorder](Profiling.Recorder.md).sampleBlockCount

## Declaration

```csharp
public int sampleBlockCount;
```

### Description

Number of time Begin/End pairs was called during the previous frame. (Read Only)

The counter represents the number of complete or running profiling block during previous frame.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    Recorder materialSetPass;
    void Start()
    {
        materialSetPass = Recorder.Get("Material.SetPassFast");
        materialSetPass.enabled = true;
    }

    void Update()
    {
        if (materialSetPass.isValid)
            Debug.Log("Material SetPass count: " + materialSetPass.sampleBlockCount);
    }
}
```
