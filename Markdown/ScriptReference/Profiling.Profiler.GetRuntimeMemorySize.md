---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetRuntimeMemorySize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetRuntimeMemorySize.html"
source_sha256: 7e369d653bc7821f0b43bd78063311c13a39247a5e568294b9257afd65d543d5
---

**Method group is Obsolete**

# [Profiler](Profiling.Profiler.md).GetRuntimeMemorySize

## Declaration

```csharp
Obsolete 


public static int GetRuntimeMemorySize(Object o);
```

### Description

Returns the runtime memory usage of the resource.

This has been implemented for the following resource types:
Mesh, Texture, Audio, Animation and Materials
Only available in development players and editor.

```csharp
using UnityEngine;
using UnityEngine.Profiling;

public class Example : MonoBehaviour
{
    void Update()
    {
        Texture[] textures = Resources.FindObjectsOfTypeAll<Texture>();
        foreach (Texture t in textures)
        {
            Debug.Log("Texture object " + t.name + " using: " + Profiler.GetRuntimeMemorySize(t) + "Bytes");
        }
    }
}
```
