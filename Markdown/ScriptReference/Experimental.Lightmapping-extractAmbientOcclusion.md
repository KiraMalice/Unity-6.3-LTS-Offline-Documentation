---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Lightmapping-extractAmbientOcclusion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Lightmapping-extractAmbientOcclusion.html"
source_sha256: 2855226356e713a14c0cead8c9ca8579d1fba05a2c086d69f58850ab97c7d5b0
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Lightmapping](Experimental.Lightmapping.md).extractAmbientOcclusion

## Declaration

```csharp
Obsolete 

public static bool extractAmbientOcclusion;
```

### Description

Writes out the filtered Ambient Occlusion texture to disk when the Lighting Data Asset is created and will be located next to the other lightmaps. This only works in On Demand mode and if Ambient Occlusion is turned on. Please note that the values from the direct and indirect exposure sliders are not applied.
