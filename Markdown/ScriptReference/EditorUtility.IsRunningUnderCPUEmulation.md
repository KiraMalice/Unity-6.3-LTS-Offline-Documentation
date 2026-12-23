---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.IsRunningUnderCPUEmulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.IsRunningUnderCPUEmulation.html"
source_sha256: 421986be1e1d48950e36f6afc666b63d9bc33c69076e0e2ec504a01882965cb0
---

# [EditorUtility](EditorUtility.md).IsRunningUnderCPUEmulation

## Declaration

```csharp
public static bool IsRunningUnderCPUEmulation();
```

### Description

Gets a boolean value. This value indicates whether your CPU is unable to execute Unity natively and is running an emulated version.

This property returns true if your computer is running Unity via emulation. For instance, if you are using [Rosetta 2](https://developer.apple.com/documentation/apple_silicon/about_the_rosetta_translation_environment).
