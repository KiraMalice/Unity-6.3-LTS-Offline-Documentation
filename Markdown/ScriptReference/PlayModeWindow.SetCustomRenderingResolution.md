---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayModeWindow.SetCustomRenderingResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayModeWindow.SetCustomRenderingResolution.html"
source_sha256: 707b03371369b57328cffd4c769d9f2185edaab8f52dc4dcbcaedeeb403725be
---

# [PlayModeWindow](PlayModeWindow.md).SetCustomRenderingResolution

## Declaration

```csharp
public static void SetCustomRenderingResolution(uint width,
uint height,
string baseName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The custom resolution width. |
| height | The custom resolution height. |
| baseName | The basename for the custom resolution entry. |

### Description

Adds a new Custom resolution entry with the specified baseName. If an entry with the same baseName already exists, this method updates the resolution of this entry with the new values.
