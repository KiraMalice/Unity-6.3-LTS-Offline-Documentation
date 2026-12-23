---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FileUtil.MoveFileOrDirectory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FileUtil.MoveFileOrDirectory.html"
source_sha256: 25ff14015f8590f34947f0c02ae6dfffc3cd028440cbbcb852cae5a5a5acf280
---

# [FileUtil](FileUtil.md).MoveFileOrDirectory

## Declaration

```csharp
public static void MoveFileOrDirectory(string source,
string dest);
```

### Description

Moves a file or a directory from a given path to another path.

This function's path is relative to the project root folder but it can also accept absolute paths.  
  
All file separators should be forward ones "/".  
  
Make sure to include the name of the files or directories at the end of the `dest` argument.

```csharp
using UnityEngine;
using UnityEditor;

public class MoveFile : MonoBehaviour
{
    [MenuItem("Example/Move Something")]
    static void MoveSomething()
    {
        FileUtil.MoveFileOrDirectory("sourcepath/YourFileOrFolder", "destpath/YourFileOrFolder");
    }
}
```
