---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.Clear.html"
source_sha256: e5e05dfeba680a59394c67e9080cc5f4a4898a103cba7853180738c46f79ff85
---

# [Lightmapping](Lightmapping.md).Clear

## Declaration

```csharp
public static void Clear();
```

### Description

Deletes all runtime data for the currently loaded Scenes.

This method deletes the following: baked and real-time lightmaps, Enlighten Realtime Global Illumination metadata, baked output on Lights, and baked and real-time data on instances (index, ST and per-instance UVs).  
  
This method does not delete lightmaps, Reflection Probes, or the Lighting Data Asset. See also: [Lightmapping.ClearLightingDataAsset](Lightmapping.ClearLightingDataAsset.md).
