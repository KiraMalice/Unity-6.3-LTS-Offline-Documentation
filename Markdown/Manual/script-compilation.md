---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/script-compilation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/script-compilation.html"
source_sha256: fe0aeeacbcc41b1da611259ca1397057863d1b63f29dbf7203064c39aad58242
---

# Script compilation

This section contains information on how Unity compiles your scripts and in what order.

| **Topic** | **Description** |
| --- | --- |
| **[Burst compilation](script-compilation-burst.md)** | Use Burst to compile compatible sections of your C# code into highly-optimized native CPU code. |
| **[Conditional compilation](conditional-compilation.md)** | Use and define preprocessor directives to selectively include or exclude sections of your code for compilation. |
| **[Organize scripts into assemblies](assembly-definition-files.md)** | Information about assembly definitions, which you can use to organize the scripts in your project. |
| **[Managed code stripping](managed-code-stripping.md)** | Understand and configure managed code stripping, which removes unused code from a build and helps decrease the final build size of your application. |
| **[Code analysis and source generation](roslyn-analyzers.md)** | Use analyzers to inspect your code for style, quality, and other issues. |
| **[Fix compilation errors in Safe Mode](SafeMode.md)** | Understand Unity’s Safe Mode, a mode that the Unity Editor enters if there are compilation errors in your project. |

## Additional resources

- [C# compiler and language version reference](csharp-compiler.md)
- [Scripting back ends](scripting-backends.md)
- [Code reload and serialization](code-reload-serialization.md)
