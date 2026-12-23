---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSCommandInitializationData.GetFlag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSCommandInitializationData.GetFlag.html"
source_sha256: 560cdba55186641cd47671862e296f4f44885b283f9d9e65d2c24812c453352a
---

# [DLSSCommandInitializationData](NVIDIA.DLSSCommandInitializationData.md).GetFlag

## Declaration

```csharp
public bool GetFlag(NVIDIA.DLSSFeatureFlags flag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flag | The feature flag to get the state from. |

### Returns

**bool**
Indicates whether the feautre state is set or unset.

### Description

Helper function. Gets weither if a DLSS feature is set or unset. Additional resources: [DLSSFeatureFlags](NVIDIA.DLSSFeatureFlags.md).
