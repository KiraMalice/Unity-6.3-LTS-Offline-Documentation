---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/roslyn-analyzers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/roslyn-analyzers.html"
source_sha256: 60cc8d478b42293a1369f505688912601eab1d1703b3fe41a39cb7162ea6863c
---

# Code analysis and source generation

A code analyzer examines your source code and reports diagnostics to help find errors or enforce rules. A source generator runs during compilation and creates additional source code that becomes part of your program.

In the C#/.NET ecosystem, source generators and analyzers are both built on the same Roslyn compiler platform, and analyzers are typically referred to as Roslyn analyzers.

Both analyzers and source generators are imported as managed plugins to your Unity project. You can either write your own analyzer or source generator or import existing third party libraries.

**Note**: Roslyn analyzers are only compatible with the [IDEs that Unity supports](scripting-ide-support.md).

For more information about how to write and use Roslyn analyzers, refer to [Analyzer Configuration](https://docs.microsoft.com/en-us/visualstudio/code-quality/use-roslyn-analyzers?view=vs-2019) and [Get started with Roslyn analyzers](https://docs.microsoft.com/en-us/visualstudio/extensibility/getting-started-with-roslyn-analyzers?view=vs-2019) in the Microsoft documentation.

| **Topic** | **Description** |
| --- | --- |
| **[Create and use a source generator](create-source-generator.md)** | Create a simple source generator and configure the Unity Editor to use it for your Unity project code. |
| **[Create and use a Roslyn analyzer](create-roslyn-analyzer.md)** | Create a simple Roslyn analyzer and configure the Unity Editor to use it for your Unity project code. |
| **[Install and use an existing analyzer or source generator](install-existing-analyzer.md)** | Download an existing code analyzer or source generator and configure the Unity Editor to use it for your Unity project code. |
| **[Additional files for Roslyn analyzers and source generators](roslyn-analyzers-additional-files.md)** | Define additional text files for Roslyn analyzers or source generators to use. |
| **[Analyzer scope and rule set files](analyzer-scope-and-diagnostics.md)** | Control which parts of your code are subject to code analysis and customize diagnostic levels per-assembly. |

## Additional resources

- [C# compiler](csharp-compiler.md)
- [Debugging with Roslyn analyzers](https://unity.com/how-to/debugging-with-rosyln-analyzers)
