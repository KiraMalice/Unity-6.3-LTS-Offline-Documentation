---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetParticleSystemNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetParticleSystemNames.html"
source_sha256: 3ab6338193b468c2109be03d86e2fcbf6389d8c60614bed860307eb29840ae5f
---

# [VisualEffect](VFX.VisualEffect.md).GetParticleSystemNames

## Declaration

```csharp
public void GetParticleSystemNames(List<string> names);
```

### Parameters

| Parameter | Description |
| --- | --- |
| names | The List that this function populates with the particle system names. |

### Description

Gets the name of every particle system.

Preallocating the input list speeds up the retrieval process.
