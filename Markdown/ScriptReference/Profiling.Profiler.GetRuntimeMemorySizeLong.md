---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetRuntimeMemorySizeLong.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetRuntimeMemorySizeLong.html"
source_sha256: 292ce35275767e5fcd555d3c0f19324fba11d82585aa19e78fbf0e2e7cee6227
---

# [Profiler](Profiling.Profiler.md).GetRuntimeMemorySizeLong

## Declaration

```csharp
public static long GetRuntimeMemorySizeLong(Object o);
```

### Parameters

| Parameter | Description |
| --- | --- |
| o | The target Unity object. |

### Returns

**long**
The amount of native-memory used by a Unity object. This returns 0 if the Profiler is not available.

### Description

Gathers the native-memory used by a Unity object.

```csharp
using UnityEngine;
using System.Collections;
using UnityEngine.Profiling;

public class ExampleClass : MonoBehaviour
{
    void Update()
    {
        Object[] textures = Resources.FindObjectsOfTypeAll(typeof(Texture));
        foreach (Texture t in textures)
        {
            Debug.Log("Texture object " + t.name + " using: " + Profiler.GetRuntimeMemorySizeLong((Texture)t) + "Bytes");
        }
    }
}
```
