---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.FindSubshaderTagValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.FindSubshaderTagValue.html"
source_sha256: 985435c8cc2d542f334d5f3a93e23d763cffbddbf6f10577b542bac80ac2b36e
---

# [Shader](Shader.md).FindSubshaderTagValue

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public Rendering.ShaderTagId FindSubshaderTagValue(int subshaderIndex,
Rendering.ShaderTagId tagName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| subshaderIndex | The index of the SubShader. |
| tagName | The name of the tag. |

### Description

Searches for the tag specified by `tagName` on the SubShader specified by `subshaderIndex` and returns the value of the tag.
