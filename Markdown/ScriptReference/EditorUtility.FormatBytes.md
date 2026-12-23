---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.FormatBytes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.FormatBytes.html"
source_sha256: ab8a7ca1ad3a8f00d8a356a7ff376d0df059f66306827c69637a7b20cc4ccb15
---

# [EditorUtility](EditorUtility.md).FormatBytes

## Declaration

```csharp
public static string FormatBytes(int bytes);
```

### Description

Returns a text for a number of bytes.

```csharp
using UnityEngine;
using UnityEditor;

public class FormatBytesExample : MonoBehaviour
{
    void Start()
    {
        // prints "100 bytes"
        print(EditorUtility.FormatBytes(100));

        // prints "2.0 KB"
        print(EditorUtility.FormatBytes(2048));
    }
}
```
