---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.SetEnabledViewTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.SetEnabledViewTypes.html"
source_sha256: fdd965fc1bb8ec216224f9309f2a8d606f96fa7dc51085fdda2c1164bf957f79
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).SetEnabledViewTypes

## Declaration

```csharp
public void SetEnabledViewTypes(BatchCullingViewType[] viewTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| viewTypes | The [BatchCullingViewType](Rendering.BatchCullingViewType.md) array. |

### Description

Set the combination of [BatchCullingViewType](Rendering.BatchCullingViewType.md) for which this [BatchRendererGroup](Rendering.BatchRendererGroup.md) should receive an `OnPerformCulling` callback.
