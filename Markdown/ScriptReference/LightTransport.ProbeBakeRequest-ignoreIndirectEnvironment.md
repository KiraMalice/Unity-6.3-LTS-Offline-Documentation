---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ProbeBakeRequest-ignoreIndirectEnvironment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ProbeBakeRequest-ignoreIndirectEnvironment.html"
source_sha256: 5419c09a06a3f9cf357a4ff86654c3316eb0d6caf15f981ae76cc618a0195ea0
---

# [ProbeBakeRequest](LightTransport.ProbeBakeRequest.md).ignoreIndirectEnvironment

## Declaration

```csharp
public bool ignoreIndirectEnvironment;
```

### Description

When true ignores baking indirect environment lighting into the probe.

When rendering objects using Sky Occlusion the environment lighting is applied by the shader at runtime. So to avoid double contribution of environment lighting it is ignored.
