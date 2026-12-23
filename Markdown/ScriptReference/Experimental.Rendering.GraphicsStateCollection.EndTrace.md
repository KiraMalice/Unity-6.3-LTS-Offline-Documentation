---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.EndTrace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.EndTrace.html"
source_sha256: ee1fec740a24f2acafd0839f7ac21c73af6fdceac1fdf537d2273dbb574a435e
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).EndTrace

## Declaration

```csharp
public void EndTrace();
```

### Description

Stop tracing shader variants and graphics states encountered at runtime.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;

public class EndTraceExample : MonoBehaviour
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

Additional resources: [BeginTrace](Experimental.Rendering.GraphicsStateCollection.BeginTrace.md), [isTracing](Experimental.Rendering.GraphicsStateCollection-isTracing.md), [WarmUp](Experimental.Rendering.GraphicsStateCollection.WarmUp.md).
