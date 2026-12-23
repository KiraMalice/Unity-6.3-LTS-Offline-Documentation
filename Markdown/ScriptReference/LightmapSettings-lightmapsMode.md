---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapSettings-lightmapsMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapSettings-lightmapsMode.html"
source_sha256: b35eef0596dc840ca7e476d9b5a398b772fe8ab6cd96a0fa5ef78562c53148d1
---

# [LightmapSettings](LightmapSettings.md).lightmapsMode

## Declaration

```csharp
public static LightmapsMode lightmapsMode;
```

### Description

NonDirectional or CombinedDirectional Specular lightmaps rendering mode.

Note: this property is only serialized when building the player. In all the other cases it's the responsibility of the Unity lightmapping system (or a custom script that brings external lightmapping data) to set it when the Scene loads or playmode is entered.  
  
You can continue reading [here](../Manual/LightmappingDirectional.md) if you want to know what the different lightmap modes do.
