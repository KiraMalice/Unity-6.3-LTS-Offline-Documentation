---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.IsDefineConstraintsCompatible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.IsDefineConstraintsCompatible.html"
source_sha256: ede11d9797b4b9e582b26665640a54dabc2e231482dc101e906ea73e2130fc97
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).IsDefineConstraintsCompatible

## Declaration

```csharp
public static bool IsDefineConstraintsCompatible(string[] defines,
string[] defineConstraints);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defines | A string array of #define directives. |
| defineConstraints | A string array of #define directives to to check compatibility against. |

### Returns

**bool**
True if the specified #define constraints are satisfied by the specified #define directives. Otherwise returns False.

### Description

Allows you to test whether the specified #define constraints are satisfied by the specified list of #define directives.

Additional resources: [Assembly](Compilation.Assembly.md), [CompilationPipeline](Compilation.CompilationPipeline.md).
