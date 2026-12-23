---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.ReferenceProbePostProcessor.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.ReferenceProbePostProcessor.Initialize.html"
source_sha256: 97d70f09fd48271085e9fe3675771e82d56fd780644cf20c4f86ee4e2fff72ea
---

# [ReferenceProbePostProcessor](LightTransport.PostProcessing.ReferenceProbePostProcessor.md).Initialize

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

Initialize the [ReferenceProbePostProcessor](LightTransport.PostProcessing.ReferenceProbePostProcessor.md).

Must be called before using the other methods provided by the interface.
