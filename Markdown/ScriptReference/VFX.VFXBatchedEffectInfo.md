---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXBatchedEffectInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXBatchedEffectInfo.html"
source_sha256: 5ccf8c7425b993956af5f71a09e767a5f365bb314ba08fb7656a671ad37ed1ea
---

# VFXBatchedEffectInfo

struct in
UnityEngine.VFX

## Declaration

```csharp

```

### Description

This structure provides runtime information on how Unity batches a [VisualEffectAsset](VFX.VisualEffectAsset.md).

### Properties

| Property | Description |
| --- | --- |
| [activeBatchCount](VFX.VFXBatchedEffectInfo-activeBatchCount.md) | The number of active batches the VisualEffectAsset uses. |
| [activeInstanceCount](VFX.VFXBatchedEffectInfo-activeInstanceCount.md) | The number of active VisualEffect instances of this VisualEffectAsset. |
| [inactiveBatchCount](VFX.VFXBatchedEffectInfo-inactiveBatchCount.md) | The number of inactive batches that are allocated for later reuse. |
| [maxInstancePerBatchCapacity](VFX.VFXBatchedEffectInfo-maxInstancePerBatchCapacity.md) | The maximum number of VisualEffect that can be instanciated in a single batch. |
| [totalCPUSizeInBytes](VFX.VFXBatchedEffectInfo-totalCPUSizeInBytes.md) | The CPU size, in bytes, that the batches of this VisualEffectAsset use. |
| [totalGPUSizeInBytes](VFX.VFXBatchedEffectInfo-totalGPUSizeInBytes.md) | The GPU size, in bytes, that the batches of this VisualEffectAsset use. |
| [totalInstanceCapacity](VFX.VFXBatchedEffectInfo-totalInstanceCapacity.md) | The total number of VisualEffect that can be instanciated with the current allocated batches. |
| [unbatchedInstanceCount](VFX.VFXBatchedEffectInfo-unbatchedInstanceCount.md) | The number of VisualEffect instances that are not batched. |
| [vfxAsset](VFX.VFXBatchedEffectInfo-vfxAsset.md) | The VisualEffectAsset associated with this Batched Effect Info. |
