---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.Target.CopyDestination.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.Target.CopyDestination.html"
source_sha256: 02f55fbc53389756d4208f19b72687fa6f8bac749a0b6dcfc6241992946aeb72
---

# [GraphicsBuffer.Target](GraphicsBuffer.Target.md).CopyDestination

## Declaration

```csharp

```

### Description

GraphicsBuffer can be used as a destination for CopyBuffer.

The destination buffer for [Graphics.CopyBuffer](Graphics.CopyBuffer.md) or [CommandBuffer.CopyBuffer](Rendering.CommandBuffer.CopyBuffer.md) must have `CopyDestination` target set.
This target is most often combined with other target flags.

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
        src.SetData(new ushort[] {1, 10, 100});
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

Additional resources: [Graphics.CopyBuffer](Graphics.CopyBuffer.md), [CommandBuffer.CopyBuffer](Rendering.CommandBuffer.CopyBuffer.md), [GraphicsBuffer.Target.CopySource](GraphicsBuffer.Target.CopySource.md).
