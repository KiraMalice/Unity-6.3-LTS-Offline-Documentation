---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.BeginTrace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.BeginTrace.html"
source_sha256: 6d33b665563e7186bdbe268f0acd5eed079c900a1502a095621a332b5abcecba
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).BeginTrace

## Declaration

```csharp
public bool BeginTrace();
```

### Returns

**bool**
True if tracing successfully started, false otherwise.

### Description

Start tracing shader variants and graphics states encountered at runtime.

Graphics states will only be traced when [SystemInfo.supportsParallelPSOCreation](SystemInfo-supportsParallelPSOCreation.md) is true.
The [graphicsDeviceType](Experimental.Rendering.GraphicsStateCollection-graphicsDeviceType.md), [qualityLevelName](Experimental.Rendering.GraphicsStateCollection-qualityLevelName.md), and [runtimePlatform](Experimental.Rendering.GraphicsStateCollection-runtimePlatform.md) for this collection are set when tracing begins.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;

public class BeginTraceExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;

    void Start()
    {
        graphicsStateCollection = new GraphicsStateCollection();
        graphicsStateCollection.BeginTrace();
    }

    void OnDestroy()
    {
        graphicsStateCollection.EndTrace();
    }
}
```

Additional resources: [EndTrace](Experimental.Rendering.GraphicsStateCollection.EndTrace.md), [isTracing](Experimental.Rendering.GraphicsStateCollection-isTracing.md).
