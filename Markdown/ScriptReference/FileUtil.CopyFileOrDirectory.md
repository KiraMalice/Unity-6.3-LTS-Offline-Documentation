---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FileUtil.CopyFileOrDirectory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FileUtil.CopyFileOrDirectory.html"
source_sha256: 737e6cbd761ad2242d0b5f3bd5a8894a54fc0bfb4c7b73424b7d65e1203a0a38
---

# [FileUtil](FileUtil.md).CopyFileOrDirectory

## Declaration

```csharp
public static void CopyFileOrDirectory(string source,
string dest);
```

### Description

Copies a file or a directory.

This function's path can be relative to the project root folder or be an absolute path.  
  
All file separators should be forward ones "/".  
  
Make sure to include the name of the files or directories at the end of the `dest` argument.

```csharp
using UnityEngine;
using UnityEditor;

public class CopyFile : MonoBehaviour
{
    [MenuItem("Example/Copy Something")]
    static void CopySomething()
    {
        FileUtil.CopyFileOrDirectory("sourcepath/YourFileOrFolder", "destpath/YourFileOrFolder");
    }
}
```
