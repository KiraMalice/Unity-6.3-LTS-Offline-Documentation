---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Il2CppCompilerConfiguration.Master.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Il2CppCompilerConfiguration.Master.html"
source_sha256: 346c4248c440659934579ce66448a0fd625b009e6e2a7c9a0543bc6c9f8dc88e
---

# [Il2CppCompilerConfiguration](Il2CppCompilerConfiguration.md).Master

## Declaration

```csharp

```

### Description

Master configuration enables all possible optimizations, squeezing every bit of performance possible. For instance, on platforms that use the MSVC++ compiler, this option enables link-time code generation. Compiling code using this configuration can take significantly longer than it does using the Release configuration. Unity recommends building the shipping version of your game using the Master configuration if the increase in build time is acceptable.
