---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FileUtil.ReplaceFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FileUtil.ReplaceFile.html"
source_sha256: 7e5a186eca561b32b4acc2fad5dc9d84bc38acdfeafaed439081b2bf47c7a7d3
---

# [FileUtil](FileUtil.md).ReplaceFile

## Declaration

```csharp
public static void ReplaceFile(string src,
string dst);
```

### Description

Replaces a file.

Replaces the file located at **dst** with the file located at **src**.
if **dst** doesnt exists it just copies the file. If **dst** exists
then it deletes it and copies the file at **src** to **dst**
Additional resources: [FileUtil.ReplaceDirectory](FileUtil.ReplaceDirectory.md).

```csharp
using UnityEngine;
using UnityEditor;

public class ReplaceFile : MonoBehaviour
{
    [MenuItem("Example/Replace Something")]
    static void ReplaceSomething()
    {
        FileUtil.ReplaceFile("sourcepath/YourFileOrFolder", "destpath/YourReplacedFileOrFolder");
    }
}
```
