---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetOutputEventNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetOutputEventNames.html"
source_sha256: c8e4f4166482899157bd10488c137a4b999842d390d7bc8904a20bf88b644d06
---

# [VisualEffect](VFX.VisualEffect.md).GetOutputEventNames

## Declaration

```csharp
public void GetOutputEventNames(List<string> names);
```

### Parameters

| Parameter | Description |
| --- | --- |
| names | The List that this function populates with the output event system names. |

### Description

Gets the name of every output event system.

Preallocating the input list speeds up the retrieval process.
