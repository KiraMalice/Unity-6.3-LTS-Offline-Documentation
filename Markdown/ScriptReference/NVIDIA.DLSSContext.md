---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSContext.html"
source_sha256: 6fee209789e5cb28b1d00234dd1f58110e3ebc048a5b220109020baf402ec166
---

# DLSSContext

class in
UnityEngine.NVIDIA

/

Implemented in:[UnityEngine.NVIDIAModule](UnityEngine.NVIDIAModule.md)

## Declaration

```csharp

```

### Description

Represents the state of DLSS.

This class must be persistent, since internally it keeps track of history buffers and other important implementation details. To modify the results of DLSS, alter values in the ExecuteData property and then run [GraphicsDevice.ExecuteDLSS](NVIDIA.GraphicsDevice.ExecuteDLSS.md).

### Properties

| Property | Description |
| --- | --- |
| [executeData](NVIDIA.DLSSContext-executeData.md) | The mutable state of the current DLSS object. |
| [initData](NVIDIA.DLSSContext-initData.md) | The immutable initialization data the DLSSContext requires. |
