---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.BakeReflectionProbe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.BakeReflectionProbe.html"
source_sha256: 8c621b90954250085f177600c6b616770b817f1a50010741afc9af61c0758732
---

# [Lightmapping](Lightmapping.md).BakeReflectionProbe

## Declaration

```csharp
public static bool BakeReflectionProbe(ReflectionProbe probe,
string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| probe | Target probe. |
| path | The location where cubemap will be saved. |

### Returns

**bool**
Returns true if baking was succesful.

### Description

Starts a synchronous bake job for the probe.

Returns when the baking has finished.
Additional resources: [ReflectionProbe](ReflectionProbe.md).
