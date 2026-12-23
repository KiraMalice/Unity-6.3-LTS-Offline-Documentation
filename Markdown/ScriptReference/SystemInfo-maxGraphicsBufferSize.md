---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-maxGraphicsBufferSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-maxGraphicsBufferSize.html"
source_sha256: ac8ecd90ce93e0d2eca56c88fd3b6175d09af81eafda34a980e33ed1fdd00310
---

# [SystemInfo](SystemInfo.md).maxGraphicsBufferSize

## Declaration

```csharp
public static long maxGraphicsBufferSize;
```

### Description

The maximum size of a graphics buffer ([GraphicsBuffer](GraphicsBuffer.md), [ComputeBuffer](ComputeBuffer.md), vertex/index buffer, etc.) in bytes (Read Only).

Any GPU buffer ([GraphicsBuffer](GraphicsBuffer.md), [ComputeBuffer](ComputeBuffer.md) or a vertex/index buffer used by a [Mesh](Mesh.md)) can not
be larger than this amount of bytes.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // prints maximum graphics buffer size, in megabytes
        var maxSizeMb = SystemInfo.maxGraphicsBufferSize / 1024 / 1024;
        Debug.Log($"Maximum graphics buffer size is {maxSizeMb} MB");
    }
}
```
