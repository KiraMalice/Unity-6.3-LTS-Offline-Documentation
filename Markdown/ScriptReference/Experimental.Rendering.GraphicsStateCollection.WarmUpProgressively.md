---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.WarmUpProgressively.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.WarmUpProgressively.html"
source_sha256: 7cb462365e2dedb773ccdf11a69001d5ce90655936e210de837f8c8d11102334
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).WarmUpProgressively

## Declaration

```csharp
public Unity.Jobs.JobHandle WarmUpProgressively(int count,
Unity.Jobs.JobHandle dependency);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | The maximum number of variant permutations to warm up. |
| dependency | Job to wait for. |

### Returns

**JobHandle**
Handle to prewarming job.

### Description

Prewarms the given number of shader variant state permutations using associated graphics states.

Full graphics state collection warmup is only supported when [SystemInfo.supportsParallelPSOCreation](SystemInfo-supportsParallelPSOCreation.md) is true.
Otherwise, behavior falls back to the legacy [ShaderVariantCollection.WarmUp](ShaderVariantCollection.WarmUp.md) and `count` restricts the maximum number of shader variants instead of shader variant permutations.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;
using Unity.Jobs;

public class GraphicsStateCollectionWarmup : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;
    public int statesToWarmup;

    void Start()
    {
        JobHandle handle = graphicsStateCollection.WarmUpProgressively(statesToWarmup);
    }
}
```

Additional resources: [WarmUp](Experimental.Rendering.GraphicsStateCollection.WarmUp.md), [isWarmedUp](Experimental.Rendering.GraphicsStateCollection-isWarmedUp.md), [completedWarmupCount](Experimental.Rendering.GraphicsStateCollection-completedWarmupCount.md), [ShaderVariantCollection.WarmUp](ShaderVariantCollection.WarmUp.md).
