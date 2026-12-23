---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.IProbePostProcessor.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.IProbePostProcessor.Initialize.html"
source_sha256: e3b2ffce9c2c8f9ce22fc14ad4622766f6812232f6ca79a6ca96ca64ce1974b3
---

# [IProbePostProcessor](LightTransport.PostProcessing.IProbePostProcessor.md).Initialize

## Declaration

```csharp
public bool Initialize(LightTransport.IDeviceContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |

### Returns

**bool**
True if the initialization was successful.

### Description

Initialize the [IProbePostProcessor](LightTransport.PostProcessing.IProbePostProcessor.md).

Must be called before using the other methods provided by the interface.
