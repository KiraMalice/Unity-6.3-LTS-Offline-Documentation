---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbeProxyVolume.DataFormat.HalfFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbeProxyVolume.DataFormat.HalfFloat.html"
source_sha256: 7b47225298bd43897835f014c24d622f14bc6bd70be34ed1c40193bf51b3ad4c
---

# [LightProbeProxyVolume.DataFormat](LightProbeProxyVolume.DataFormat.md).HalfFloat

[Switch to Manual](../Manual/class-LightProbeProxyVolume.md "Go to LightProbeProxyVolume Component in the Manual")

## Declaration

```csharp

```

### Description

A 16-bit half floating-point format is used for the Light Probe Proxy Volume 3D texture.

Using this format will incur a CPU performance impact since the data has to be converted from float to half-float when generating the 3D texture data associated with the Light Probe Proxy Volume component.  
  
Texture sampling perfomance will increase on the GPU when using this format. Additionally, less GPU memory will be used.
