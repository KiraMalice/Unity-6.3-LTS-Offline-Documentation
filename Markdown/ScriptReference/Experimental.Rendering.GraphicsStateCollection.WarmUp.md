---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.WarmUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.WarmUp.html"
source_sha256: 8d64e73c8187c984aa1352907547a983dfb584358fa0ce8dc5978169478c7f3b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).WarmUp

## Declaration

```csharp
public Unity.Jobs.JobHandle WarmUp(Unity.Jobs.JobHandle dependency);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dependency | Job to wait for. |

### Returns

**JobHandle**
Handle to prewarming job.

### Description

Prewarms all shader variants in this collection using associated graphics states.

This will result in the GPU representation of the stored shader variants being created.
Full graphics state collection warmup is only supported when [SystemInfo.supportsParallelPSOCreation](SystemInfo-supportsParallelPSOCreation.md) is true.
Otherwise, behavior falls back to the legacy [ShaderVariantCollection.WarmUp](ShaderVariantCollection.WarmUp.md).
The JobHandle returned by this method can be used to control if the creation of GPU representations occurs synchronously or asynchronously.  
  
The example below will perform the warm up asynchronously.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;
using Unity.Jobs;

public class WarmUpExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;

    void Start()
    {
        JobHandle handle = graphicsStateCollection.WarmUp();
    }
}
```

Below is an example of how to wait on the completion of the job handle in order to perform operations synchronously.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;
using Unity.Jobs;

public class WarmUpSynchronousExample : MonoBehaviour
{
    public GraphicsStateCollection graphicsStateCollection;

    void Start()
    {
        JobHandle handle = graphicsStateCollection.WarmUp();
        handle.Complete();
    }
}
```

Prewarming can also be linked to other jobs using the input dependency and returned JobHandle.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;
using Unity.Jobs;

public class WarmUpSynchronousExample : MonoBehaviour
{
    struct PostWarmUpJob : IJob
    {
        public void Execute()
        {
            Debug.Log("WarmUp is complete");
        }
    }

    public GraphicsStateCollection graphicsStateCollection;
    public JobHandle inputJobHandle;

    void Start()
    {
        JobHandle handle = graphicsStateCollection.WarmUp(inputJobHandle);

        var job = new PostWarmUpJob();
        job.Schedule(handle);
    }
}
```

Additional resources: [WarmUpProgressively](Experimental.Rendering.GraphicsStateCollection.WarmUpProgressively.md), [isWarmedUp](Experimental.Rendering.GraphicsStateCollection-isWarmedUp.md), [ShaderVariantCollection.WarmUp](ShaderVariantCollection.WarmUp.md).
