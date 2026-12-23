---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSContext-executeData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSContext-executeData.html"
source_sha256: 67b4054f8099a4386c140a6482c1befff9c44e6461b236524fcee2f905283bc8
---

# [DLSSContext](NVIDIA.DLSSContext.md).executeData

## Declaration

```csharp
public ref NVIDIA.DLSSCommandExecutionData executeData;
```

### Description

The mutable state of the current DLSS object.

To change the results of DLSS, modify this state prior to calling [GraphicsDevice.ExecuteDLSS](NVIDIA.GraphicsDevice.ExecuteDLSS.md). Additional resources: [DLSSCommandExecutionData](NVIDIA.DLSSCommandExecutionData.md).
