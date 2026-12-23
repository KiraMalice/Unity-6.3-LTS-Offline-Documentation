---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingContext-viewID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingContext-viewID.html"
source_sha256: 18c8eaecd1cd38657b55e28778d92a8312f9294b257cbba92781575003312288
---

# [BatchCullingContext](Rendering.BatchCullingContext.md).viewID

## Declaration

```csharp
public Rendering.BatchPackedCullingViewID viewID;
```

### Description

The ID of the object from which the culling is invoked. Usage example: store culling-related data for each object.

```csharp
// Example of per-view data, indexed by view ID

using System;
using UnityEngine;

public class CullingExample : MonoBehaviour
{
    private BatchRendererGroup batchRendererGroup;
    private Dictionary<BatchPackedCullingViewID, MyViewData> myPerViewData = new Dictionary<BatchPackedCullingViewID, MyViewData>();

    void Start()
    {
        batchRendererGroup = new BatchRendererGroup(this.OnPerformCulling, IntPtr.Zero);
    }

    public JobHandle OnPerformCulling(
        BatchRendererGroup rendererGroup,
        BatchCullingContext cullingContext,
        BatchCullingOutput cullingOutput,
        IntPtr userContext)
    {
        if (!myPerViewData.ContainsKey(cullingContext.viewID))
        {
            // If the data doesn't exist for the current view, create it.
            myPerViewData[cullingContext.viewID] = new MyViewData();
        }
        MyViewData currentViewData = myPerViewData[cullingContext.viewID];

        // Do stuff with the current view's data.

        /* You can also get the instance ID of the current view's gameObject
           (for example, Camera, Light, etc.) as follows: */
        int instanceID = cullingContext.viewID.GetInstanceID();

        /* The slice index depends on the view type.
           For example, for Cameras, the slice index is always zero.
           For cascaded shadow maps, it equals the index of the cascade. */
        int sliceIndex = cullingContext.viewID.GetSliceIndex();
    }
}
```
