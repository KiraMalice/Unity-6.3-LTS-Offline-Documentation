---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.FindPassTagValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.FindPassTagValue.html"
source_sha256: 136532ccd93680ff933b3ab189d3998b58a0cac12aafb750a9638160d76a608f
---

# [Shader](Shader.md).FindPassTagValue

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public Rendering.ShaderTagId FindPassTagValue(int passIndex,
Rendering.ShaderTagId tagName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| passIndex | The index of the pass. |
| tagName | The name of the tag. |

### Description

Searches for the tag specified by `tagName` on the shader's active SubShader and returns the value of the tag.

---

## Declaration

```csharp
public Rendering.ShaderTagId FindPassTagValue(int subshaderIndex,
int passIndex,
Rendering.ShaderTagId tagName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| subshaderIndex | The index of the SubShader. |
| passIndex | The index of the pass. |
| tagName | The name of the tag. |

### Description

Searches for the tag specified by `tagName` on the SubShader specified by `subshaderIndex` and returns the value of the tag.
