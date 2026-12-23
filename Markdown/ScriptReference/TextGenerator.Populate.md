---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextGenerator.Populate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextGenerator.Populate.html"
source_sha256: 6e48d5bdde201648833a757e4858516e28922d51e589744e05667acd4d0c2b40
---

# [TextGenerator](TextGenerator.md).Populate

## Declaration

```csharp
public bool Populate(string str,
TextGenerationSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| str | String to generate. |
| settings | Settings. |

### Description

Will generate the vertices and other data for the given string with the given settings.

Will only regenerate if the string AND settings are different from the last execution.
