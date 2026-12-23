---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-projectGenerationUserExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-projectGenerationUserExtensions.html"
source_sha256: cc2e4d0d24c8ca67b25636373894ff027bfe705dfeb0367c6a7f05f51e5be35c
---

# [EditorSettings](EditorSettings.md).projectGenerationUserExtensions

## Declaration

```csharp
public static string[] projectGenerationUserExtensions;
```

### Description

Controls list of extensions of files that will be included in the c# .csproj projects that Unity generates.

Use this if you have certain file formats that you'd like to add to the .csproj files for convenient editing. This setting takes a semicolon-separated string of extensions. Leading dots are optional. This setting is specific to a project.

```csharp
using UnityEngine;
using UnityEditor;

public class Example
{
    [MenuItem("TryMe/SetExtensions")]
    static void Doit()
    {
        EditorSettings.projectGenerationUserExtensions = new[] { "txt", "xml", ".cs", "myfunkyformat"};
    }
}
```
