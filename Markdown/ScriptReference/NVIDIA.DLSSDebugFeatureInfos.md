---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSDebugFeatureInfos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSDebugFeatureInfos.html"
source_sha256: fc78b9ac934ca5415e0250d6af91c7c83f69202cc26c6438f8043862b435d1d9
---

# DLSSDebugFeatureInfos

struct in
UnityEngine.NVIDIA

/

Implemented in:[UnityEngine.NVIDIAModule](UnityEngine.NVIDIAModule.md)

## Declaration

```csharp

```

### Description

Represents debug information for a particular DLSSContext.

### Properties

| Property | Description |
| --- | --- |
| [execData](NVIDIA.DLSSDebugFeatureInfos-execData.md) | The last execution data which the DLSSContext during execution. Additional resources: GraphicsDevice.ExecuteDLSS |
| [featureSlot](NVIDIA.DLSSDebugFeatureInfos-featureSlot.md) | The internal feature slot ID. You can use this feature slot as a unique identifier for DLSSCommand objects. Only use this for debugging purposes. |
| [initData](NVIDIA.DLSSDebugFeatureInfos-initData.md) | The init data which the DLSSContext used. |
| [validFeature](NVIDIA.DLSSDebugFeatureInfos-validFeature.md) | Debug information that indicates whether the feature last execution was valid or not. |
