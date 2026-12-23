---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Il2CppCompilerConfiguration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Il2CppCompilerConfiguration.html"
source_sha256: 329f7e0903396df323f7f4ae9af1686209fb0aa575a5bdb0269a88ffee849db4
---

# Il2CppCompilerConfiguration

enumeration

## Declaration

```csharp

```

### Description

C++ compiler configuration used when compiling IL2CPP generated code.

### Properties

| Property | Description |
| --- | --- |
| [Debug](Il2CppCompilerConfiguration.Debug.md) | Debug configuration turns off all optimizations, which makes the code quicker to build but slower to run. |
| [Release](Il2CppCompilerConfiguration.Release.md) | Release configuration enables optimizations, so the compiled code runs faster and the binary size is smaller but it takes longer to compile. |
| [Master](Il2CppCompilerConfiguration.Master.md) | Master configuration enables all possible optimizations, squeezing every bit of performance possible. For instance, on platforms that use the MSVC++ compiler, this option enables link-time code generation. Compiling code using this configuration can take significantly longer than it does using the Release configuration. Unity recommends building the shipping version of your game using the Master configuration if the increase in build time is acceptable. |
