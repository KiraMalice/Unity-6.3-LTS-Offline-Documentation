---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsMultisampledBackBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsMultisampledBackBuffer.html"
source_sha256: 96d7808d69fd989e8cdb89d47600b268beeb1ea68763a08324a34c75175e7dbe
---

# [SystemInfo](SystemInfo.md).supportsMultisampledBackBuffer

## Declaration

```csharp
public static bool supportsMultisampledBackBuffer;
```

### Returns

**bool**
`true` if a multi-sampled back buffer is supported.

### Description

A boolean property that indicates whether multi-sampled back buffer is supported (`true` if supported, `false` if not supported).

Multi-sampled back buffer is only supported with the Player on Android and Apple devices. If it's supported, you can select the number of samples by using [Screen.SetMSAASamples](Screen.SetMSAASamples.md).
