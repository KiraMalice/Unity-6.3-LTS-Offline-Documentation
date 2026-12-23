---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-allowUnsafeCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-allowUnsafeCode.html"
source_sha256: 19c289700b0d6b2cb36cc31bb5fba35797b189eefe9457dc5ec3a3db168e26b4
---

# [PlayerSettings](PlayerSettings.md).allowUnsafeCode

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool allowUnsafeCode;
```

### Description

Allow unsafe C# code to be compiled for predefined assemblies.

Enable to pass `/unsafe` to the C# compiler when compiling predefined assemblies, such as `Assembly-CSharp.dll`. This setting only affects code that isn't compiled into separate assemblies via `.asmdef` files.
Enable this only if your project requires direct pointer manipulation for extreme performance or native C++ interoperability. For general high-performance data handling, consider using `Unity.Collections` or `System.Span<T>` first.  
  
**Warning:** Code compiled with `/unsafe` flag can bypass the .NET runtime's memory safety. An invalid memory access typically crashes the application or the Editor without a stack trace.  
  
**Note:** For `.asmdef` assemblies, enable the **Allow 'unsafe' Code** checkbox in the [Assembly Definition Inspector](../Manual/class-AssemblyDefinitionImporter.md) instead.
