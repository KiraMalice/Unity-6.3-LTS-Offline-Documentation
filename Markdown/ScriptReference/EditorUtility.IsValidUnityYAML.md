---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.IsValidUnityYAML.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.IsValidUnityYAML.html"
source_sha256: bb228346ad9d21642379fd04d3e35771f06e94d934462aa375443d5a5e016233
---

# [EditorUtility](EditorUtility.md).IsValidUnityYAML

## Declaration

```csharp
public static bool IsValidUnityYAML(string yaml);
```

### Parameters

| Parameter | Description |
| --- | --- |
| yaml | String containing the value to be parsed. |

### Description

Returns true if the provided string can be parsed as YAML.

Do not use this in performance sensitive contexts.
