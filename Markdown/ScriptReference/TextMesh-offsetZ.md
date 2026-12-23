---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-offsetZ.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-offsetZ.html"
source_sha256: 443445a0dc74bc8f95b93c6aa7e5401b2989af0582d23271c7f42afe8b6138ee
---

# [TextMesh](TextMesh.md).offsetZ

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public float offsetZ;
```

### Description

How far should the text be offset from the transform.position.z when drawing.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<TextMesh>().offsetZ = 5;
    }
}
```
