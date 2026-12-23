---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.TryGetLightingSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.TryGetLightingSettings.html"
source_sha256: 9e5f39f4264bcbb271ad191e884993ca3582ae693e943629bef88efe745983c6
---

# [Lightmapping](Lightmapping.md).TryGetLightingSettings

## Declaration

```csharp
public static bool TryGetLightingSettings(out LightingSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | See [Lightmapping.lightingSettings](Lightmapping-lightingSettings.md). |

### Returns

**bool**
Returns true if there is an object, and false if it isn't.

### Description

Fetches the Lighting Settings for the current Scene. Will return false if it is null.

Useful if you don't want an exception to be thrown if lightingSettings is null.
