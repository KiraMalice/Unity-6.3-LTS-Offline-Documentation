---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FileUtil.CopyFileOrDirectoryFollowSymlinks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FileUtil.CopyFileOrDirectoryFollowSymlinks.html"
source_sha256: 0f8e905a0fec6fe2aac33e791cb9613dd0e5e0866631247238e192f7f177702b
---

# [FileUtil](FileUtil.md).CopyFileOrDirectoryFollowSymlinks

## Declaration

```csharp
public static void CopyFileOrDirectoryFollowSymlinks(string source,
string dest);
```

### Description

Copies the file or directory.

Copies from the path suppplied as the `source` parameter to the path supplied as the `dest` parameter.  
  
In presence of symbolic links (macOS only), the actual files to
which symbolic links point to are copied, not the symbolic links themselves.  
  
Additional resources: [FileUtil.CopyFileOrDirectory](FileUtil.CopyFileOrDirectory.md).

```csharp
using UnityEngine;
using UnityEditor;

public class CopyFileSymLink : MonoBehaviour
{
    [MenuItem("Example/Copy Something SymLink")]
    static void CopySomethingSymLink()
    {
        FileUtil.CopyFileOrDirectoryFollowSymlinks("sourcepath/YourFileOrFolder", "destpath/YourFileOrFolder");
    }
}
```
