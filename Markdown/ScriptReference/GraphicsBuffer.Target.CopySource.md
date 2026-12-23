---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.Target.CopySource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.Target.CopySource.html"
source_sha256: 2589c38cf1cfb8061174e22aaec2487c8f3607e1d1124ec4ea54ba6aa0260236
---

# [GraphicsBuffer.Target](GraphicsBuffer.Target.md).CopySource

## Declaration

```csharp

```

### Description

GraphicsBuffer can be used as a source for CopyBuffer.

The source buffer for [Graphics.CopyBuffer](Graphics.CopyBuffer.md) or [CommandBuffer.CopyBuffer](Rendering.CommandBuffer.CopyBuffer.md) must have `CopySource` target set.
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

Additional resources: [Graphics.CopyBuffer](Graphics.CopyBuffer.md), [CommandBuffer.CopyBuffer](Rendering.CommandBuffer.CopyBuffer.md), [GraphicsBuffer.Target.CopyDestination](GraphicsBuffer.Target.CopyDestination.md).
