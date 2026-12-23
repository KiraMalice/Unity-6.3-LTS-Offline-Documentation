---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FileUtil.ReplaceDirectory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FileUtil.ReplaceDirectory.html"
source_sha256: 6654b61aee46355ef73ce1f47d05707dd3e583e856e631453266a08a453e5c5c
---

# [FileUtil](FileUtil.md).ReplaceDirectory

## Declaration

```csharp
public static void ReplaceDirectory(string src,
string dst);
```

### Description

Replaces a directory.

Replaces the directory located at **dst** with the directory located at **src**.
if **dst** doesnt exists it copies the file. If **dst** exists
then it deletes it and copies the directory at **src** to **dst**
Additional resources: [FileUtil.ReplaceFile](FileUtil.ReplaceFile.md).

```csharp
using UnityEngine;
using UnityEditor;

public class ReplaceDir : MonoBehaviour
{
    [MenuItem("Example/Replace Directory")]
    static void ReplaceDirectory()
    {
        FileUtil.ReplaceDirectory("sourcepath/YourFolder", "destpath/YourNewFolder");
    }
}
```
