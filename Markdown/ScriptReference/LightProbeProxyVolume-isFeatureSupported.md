---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbeProxyVolume-isFeatureSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbeProxyVolume-isFeatureSupported.html"
source_sha256: 1dc54e7ca464d1c0ad96dc7685b57eb0256e9d952c93dc1a97f8298f472f5a78
---

# [LightProbeProxyVolume](LightProbeProxyVolume.md).isFeatureSupported

[Switch to Manual](../Manual/class-LightProbeProxyVolume.md "Go to LightProbeProxyVolume Component in the Manual")

## Declaration

```csharp
public static bool isFeatureSupported;
```

### Description

Checks if Light Probe Proxy Volumes are supported.

The value depends on graphics hardware and graphics API used. LPPV requires at least **Shader Model 4**, including [TextureFormat.RGBAFloat](TextureFormat.RGBAFloat.md) 3D texture support with linear filtering.
