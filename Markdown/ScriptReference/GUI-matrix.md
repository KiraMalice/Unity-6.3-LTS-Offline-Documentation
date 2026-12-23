---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI-matrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI-matrix.html"
source_sha256: dff7917bfda44e4e779a8f1de77dc1a06c5417da9717f7ccbe00d1ffa0f00e97
---

# [GUI](GUI.md).matrix

## Declaration

```csharp
public static Matrix4x4 matrix;
```

### Description

The GUI transform matrix.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        print(GUI.matrix);
    }
}
```
