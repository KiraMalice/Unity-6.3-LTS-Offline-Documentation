---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ProbeBakeRequest-ignoreDirectEnvironment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ProbeBakeRequest-ignoreDirectEnvironment.html"
source_sha256: 7938386ee4a94298d379ec47018578a283110278a403352c5c58ecac1acc323e
---

# [ProbeBakeRequest](LightTransport.ProbeBakeRequest.md).ignoreDirectEnvironment

## Declaration

```csharp
public bool ignoreDirectEnvironment;
```

### Description

When true ignores baking direct environment lighting into the probe.

When rendering objects using Sky Occlusion the environment lighting is applied by the shader at runtime. So to avoid double contribution of environment lighting it is ignored.
