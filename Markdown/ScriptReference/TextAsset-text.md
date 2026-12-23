---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextAsset-text.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextAsset-text.html"
source_sha256: 6ad4bed529fa8e039d33224ec87bb1a16d9e71e50db183e0847c44b48fc35e60
---

# [TextAsset](TextAsset.md).text

[Switch to Manual](../Manual/class-TextAsset.md "Go to TextAsset Component in the Manual")

## Declaration

```csharp
public string text;
```

### Description

The text contents of the file as a string. (Read Only)

Encodings are detected and interpreted automatically. Supported encodings are:

- UTF-32 Big or Little Endian with a byte order mark,
- UTF-16 Big or Little Endian with a byte order mark,
- UTF-8 with a byte order mark,
- UTF-8 without a byte order mark. This encoding is used as a fallback, if the above encodings can't decode the file without missing characters.

To use a specific encoding to decode a file, use [TextAsset.bytes](TextAsset-bytes.md) and C# encoding classes.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    TextAsset asset;

    void Start()
    {
        Debug.Log(asset.text);
    }
}
```

Additional resources: [bytes](TextAsset-bytes.md), [GetData](TextAsset.GetData.md), [Text Assets](../Manual/class-TextAsset.md).
