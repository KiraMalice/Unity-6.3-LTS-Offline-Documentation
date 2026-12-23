---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-vertexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-vertexCount.html"
source_sha256: c3fb7eb80edfa3eda901825d98d2a5a4183c2280e5a8a4ee4a0023e234197860
---

# [Mesh](Mesh.md).vertexCount

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int vertexCount;
```

### Description

Returns the number of vertices in the Mesh (Read Only).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        print(mesh.vertexCount);
    }
}
```
