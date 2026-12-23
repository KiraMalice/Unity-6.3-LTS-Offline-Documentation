---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.AssemblyBuilder-buildFinished.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.AssemblyBuilder-buildFinished.html"
source_sha256: 4a83267c975305607cef6c36365fe2d10f760ceb0c8a93c3d49e2cb225899002
---

**Method group is Obsolete**

# [AssemblyBuilder](Compilation.AssemblyBuilder.md).buildFinished

## Declaration

```csharp
Obsolete
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | First parameter is the output assembly path. Second parameter are the compiler messages. |

### Description

Event that is invoked on the main thread when the assembly build finishes.

Compiler messages can be checked to see if there are any build warnings and errors. Assembly build failed if there any build errors.
