---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.RenderSettings-useRadianceAmbientProbe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.RenderSettings-useRadianceAmbientProbe.html"
source_sha256: e092f881f7bc90f0418ca00a89d3219782b7820eee7812c48701f34a76d4b241
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [RenderSettings](Experimental.GlobalIllumination.RenderSettings.md).useRadianceAmbientProbe

## Declaration

```csharp
public static bool useRadianceAmbientProbe;
```

### Description

If enabled, ambient trilight will be sampled using the old radiance sampling method.

This feature is here to maintain backwards compatibility for real-time ambient light when using the trilight mode. The new default behavior now uses the correct sampling behavior. Please note that the new sampling method is slower.
