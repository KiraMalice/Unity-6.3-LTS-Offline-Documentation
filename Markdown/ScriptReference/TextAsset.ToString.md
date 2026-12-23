---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextAsset.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextAsset.ToString.html"
source_sha256: f4bd011110a3c6de834c7e25e233d600650643f740128be23f3136c01e156805
---

# [TextAsset](TextAsset.md).ToString

[Switch to Manual](../Manual/class-TextAsset.md "Go to TextAsset Component in the Manual")

## Declaration

```csharp
public string ToString();
```

### Returns

**string**
The contents of the text asset as a read-only string.

### Description

Returns the contents of the TextAsset as a read-only string.

Encodings are detected and interpreted automatically. Supported encodings are:

- UTF-32 big-endian or little-endian with a byte order mark.
- UTF-16 big-endian or little-endian with a byte order mark.
- UTF-8 with a byte order mark.
- UTF-8 without a byte order mark. This encoding is used as a fallback, if the above encodings can't decode the file without missing characters.

To use a specific encoding to decode a file, use [TextAsset.bytes](TextAsset-bytes.md) and C# encoding classes.

```csharp
using UnityEngine;

public class ToStringExample : MonoBehaviour
{
    // Drag a .txt file onto this field and its contents log as a string.
    public TextAsset textFile;

    void Start()
    {
        Debug.Log("Text file converted to string: " + textFile.ToString());
    }
}
```

Additional resources: [bytes](TextAsset-bytes.md), [GetData](TextAsset.GetData.md), [Text Assets](../Manual/class-TextAsset.md).
