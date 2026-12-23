---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.IsPlaying.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.IsPlaying.html"
source_sha256: b60eea9df75ead3d246345191d0a399e8244c2442e9e23d880e59094b68e6c02
---

# [Application](Application.md).IsPlaying

## Declaration

```csharp
public static bool IsPlaying(Object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object to test. |

### Returns

**bool**
True if the object is part of the playing world.

### Description

Returns true if the given object is part of the playing world either in any kind of built Player or in Play Mode.

In a built Player, this method will always return true.  
  
In the Editor, it will return true if the Editor is in Play Mode and the provided object is part of the playing world and not, for example, part of an object that is in Prefab Mode.  
  
Additional resources: [ExecuteAlways](ExecuteAlways.md).

```csharp
using UnityEngine;

[ExecuteAlways]
public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        if (Application.IsPlaying(gameObject))
        {
            // Play logic
        }
        else
        {
            // Editor logic
        }
    }
}
```
