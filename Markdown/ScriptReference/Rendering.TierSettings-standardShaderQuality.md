---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.TierSettings-standardShaderQuality.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.TierSettings-standardShaderQuality.html"
source_sha256: a0a80bee62c8e8ab9765f807266813b0c34927744499dceeb8da500ef1da9a06
---

# [TierSettings](Rendering.TierSettings.md).standardShaderQuality

## Declaration

```csharp
public Rendering.ShaderQuality standardShaderQuality;
```

### Description

The Standard Shader Quality.

It will set one of UNITY\_PBS\_USE\_BRDF3, UNITY\_PBS\_USE\_BRDF2, UNITY\_PBS\_USE\_BRDF1 shader compiler defines (for Low, Medium, High quality respectively) and tweak UNITY\_BRDF\_PBS shader compiler define accordingly.
