---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-ambientProbe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-ambientProbe.html"
source_sha256: a5cdb275e72734977d2c3c837a0fe1b5bf1b1ffb31e70386ba3b26163b90a1fd
---

# [RenderSettings](RenderSettings.md).ambientProbe

## Declaration

```csharp
public static Rendering.SphericalHarmonicsL2 ambientProbe;
```

### Description

An ambient probe that captures environment lighting.

Unity generates the ambient probe when you generate lighting for a scene. If you haven't yet generated lighting in a scene, Unity uses a default ambient probe that matches the default skybox instead. Unity uses the ambient probe to make sure environment lighting affects your scene and the GameObjects in it by default.  
  
Unity does not use this probe to affect GameObjects that you manually associate with Light Probes and light maps in the Global Illumination system. This is because manually generated Light Probes and light maps include an environment contribution by default.  
  
As a result, adjusting this automatically generated ambient probe does not affect Enlighten Realtime Global Illumination and Baked Global Illumination lighting results. If you want to affect Global Illumination values with this ambient probe, select an [AmbientMode](Rendering.AmbientMode.md) and make any manual adjustments needed to use that mode.  
  
Additional resources: [ambientMode](RenderSettings-ambientMode.md), [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md), [The Lighting window](../Manual/lighting-window.md).
