---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextGenerator.PopulateWithErrors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextGenerator.PopulateWithErrors.html"
source_sha256: 9812ba7f0b059f6f0a28f08c4fa14115b28af584d2db5fdd9e3ea4f78eac8a25
---

# [TextGenerator](TextGenerator.md).PopulateWithErrors

## Declaration

```csharp
public bool PopulateWithErrors(string str,
TextGenerationSettings settings,
GameObject context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| str | String to generate. |
| settings | Generation settings. |
| context | The object used as context of the error log message, if necessary. |

### Returns

**bool**
True if the generation is a success, false otherwise.

### Description

Will generate the vertices and other data for the given string with the given settings.

Will only regenerate if the string AND settings are different from the last execution.
