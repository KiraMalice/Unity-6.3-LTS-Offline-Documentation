---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-decompressionFallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-decompressionFallback.html"
source_sha256: 026a40ee98fdb649115f0d650ced0740b22b9cfb639a73d25804190d17f359ff
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).decompressionFallback

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool decompressionFallback;
```

### Description

Include decompression fallback code for build files in the loader.

When enabled, decompression fallback code is included in the loader. This allows to download and run compressed builds in cases when 'Content-Encoding' response header can not be properly configured on the server side.
