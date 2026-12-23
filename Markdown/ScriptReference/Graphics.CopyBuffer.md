---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.CopyBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.CopyBuffer.html"
source_sha256: c110b3ef8759d33c48ffc054736bbd46d256f061ae0b1423322da6ad9b40cef8
---

# [Graphics](Graphics.md).CopyBuffer

## Declaration

```csharp
public static void CopyBuffer(GraphicsBuffer source,
GraphicsBuffer dest);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | The source buffer. |
| dest | The destination buffer. |

### Description

Copies the contents of one [GraphicsBuffer](GraphicsBuffer.md) into another.

The GPU copies the buffer contents efficiently.  
  
Total buffer sizes (i.e. [GraphicsBuffer.count](GraphicsBuffer-count.md) multiplied by [GraphicsBuffer.stride](GraphicsBuffer-stride.md)) must match between source and destination buffers. The source buffer must have a [GraphicsBuffer.Target.CopySource](GraphicsBuffer.Target.CopySource.md) target flag, and the destination buffer must have a [GraphicsBuffer.Target.CopyDestination](GraphicsBuffer.Target.CopyDestination.md) target flag.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // create a source index buffer and set data for it
        var src = new GraphicsBuffer(
            GraphicsBuffer.Target.Index | GraphicsBuffer.Target.CopySource,
            3, 2);
        src.SetData(new ushort[]{1, 10, 100});
        // create a destination index buffer and copy source into it
        var dst = new GraphicsBuffer(
            GraphicsBuffer.Target.Index | GraphicsBuffer.Target.CopyDestination,
            3, 2);
        Graphics.CopyBuffer(src, dst);

        // check the copied data
        var got = new ushort[3];
        dst.GetData(got);
        Debug.Log($"copied data: {got[0]}, {got[1]}, {got[2]}");

        // release the buffers
        src.Release();
        dst.Release();
    }
}
```

Additional resources: [GraphicsBuffer](GraphicsBuffer.md), [CommandBuffer.CopyBuffer](Rendering.CommandBuffer.CopyBuffer.md), [Graphics.CopyTexture](Graphics.CopyTexture.md).
