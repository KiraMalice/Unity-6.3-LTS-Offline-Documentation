---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FileUtil.GetUniqueTempPathInProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FileUtil.GetUniqueTempPathInProject.html"
source_sha256: a709b1efbbbb3f9bf448a9c6056be8eed06aa11829528efb1fa27886adeed5a5
---

# [FileUtil](FileUtil.md).GetUniqueTempPathInProject

## Declaration

```csharp
public static string GetUniqueTempPathInProject();
```

### Description

Returns a unique path in the Temp folder within your current project.

The returned path is relative to the project folder.  
  
The returned path is of a form `Temp/UnityTempFile-`*uniqueID*, where `uniqueID` is guaranteed to be
unique over space and time.  
  
You can use it to create temporary files/folders and be sure that
you are not overriding somebody else's files, plus you don't have to
keep track of the unique IDs yourself.

```csharp
using UnityEngine;
using UnityEditor;

public class GetUniqueTempPath : MonoBehaviour
{
    [MenuItem("Example/Get Unique Temp Path")]
    static void GetUniqueTempPathInProject()
    {
        Debug.Log(FileUtil.GetUniqueTempPathInProject());
    }
}
```
