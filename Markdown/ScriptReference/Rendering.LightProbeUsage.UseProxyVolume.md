---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightProbeUsage.UseProxyVolume.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightProbeUsage.UseProxyVolume.html"
source_sha256: ab6b8928399e5af3bca67fd351fcc08467bcb5f67b385ff81f231dc01b8df029
---

# [LightProbeUsage](Rendering.LightProbeUsage.md).UseProxyVolume

## Declaration

```csharp

```

### Description

Uses a 3D grid of interpolated light probes.

A **Light Probe Proxy Volume** component which may reside on the same game object or on another game object will be required. In order to use a **Light Probe Proxy Volume** component which resides on another game object, you must use the **Proxy Volume Override** property where you can specify the source game object.  
  
Surface shaders use the information associated with the proxy volume automatically. To use the proxy volume information in your custom shaders, you can use ShadeSHPerPixel function in your pixel shader.  
  
Additional resources: [Light Probes](../Manual/LightProbes.md), [Light Probe Proxy Volume](LightProbeProxyVolume.md).
