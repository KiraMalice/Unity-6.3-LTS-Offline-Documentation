---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/scripting-backends.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/scripting-backends.html"
source_sha256: 2fa3fd79f407bcbacd7815e7717da06cdde39281edceeb737b5b2dd88529241b
---

# Scripting back ends

In Unity, the scripting back end is the runtime technology that compiles and executes your C# scripts. It determines how your code is turned into executable instructions and what runtime manages it on target platforms.

| **Topic** | **Description** |
| --- | --- |
| **[Introduction to scripting back ends](scripting-backends-intro.md)** | Understand the available scripting backends and their effects on your project. |
| **[Mono scripting back end](scripting-backends-mono.md)** | Mono is a stable, mature .NET runtime that provides a managed environment for the just-in-time (JIT) compilation of your C# code. |
| **[IL2CPP scripting back end](scripting-backends-il2cpp.md)** | IL2CPP is Unity’s ahead-of-time (AOT) pipeline that converts C# intermediate language (IL) to C++, then compiles to native code. It’s required on several platforms where Mono and JIT are not supported. |

## Additional resources

- [Unity .NET implementation](overview-of-dot-net-in-unity.md)
- [Build profiles](BuildSettings.md)
