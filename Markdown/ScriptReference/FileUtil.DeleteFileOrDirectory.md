---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FileUtil.DeleteFileOrDirectory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FileUtil.DeleteFileOrDirectory.html"
source_sha256: 522b64e4772195b17cf799ba11f1d0005246b571e9e8c932524fa56caeaa8bc3
---

# [FileUtil](FileUtil.md).DeleteFileOrDirectory

## Declaration

```csharp
public static bool DeleteFileOrDirectory(string path);
```

### Description

Deletes a file or a directory given a path.

This function's path is relative to the project root folder but it can also accept absolute paths.  
  
All file separators should be forward ones "/" (Unix style).

```csharp
using UnityEngine;
using UnityEditor;

public class DeleteFile : MonoBehaviour
{
    [MenuItem("Example/Delete Something")]
    static void DeleteSomething()
    {
        FileUtil.DeleteFileOrDirectory("yourPath/YourFileOrFolder");
    }
}
```
