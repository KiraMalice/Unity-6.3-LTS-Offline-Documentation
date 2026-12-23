---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-fontSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-fontSize.html"
source_sha256: 2624ba27b4888d4d7f296af6d5b267ae22c718096fc21eab63aff60c25f28880
---

# [TextMesh](TextMesh.md).fontSize

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public int fontSize;
```

### Description

The font size to use (for [dynamic fonts](Font-dynamic.md)).

If this is set to a non-zero value, the font size specified in the font importer is overriden with a custom size.
This is only supported for fonts set to use dynamic font rendering. Other fonts will always use the default font size.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<TextMesh>().fontSize = 12;
    }
}
```
