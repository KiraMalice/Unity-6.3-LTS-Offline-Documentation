---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetIndexStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetIndexStart.html"
source_sha256: ef3fa474c4e0c66fc6735e0c30a30812a8899e63e6af5061d25ffcbe9e6b1d18
---

# [Mesh](Mesh.md).GetIndexStart

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public uint GetIndexStart(int submesh);
```

### Description

Gets the starting index location within the Mesh's index buffer, for the given `sub-mesh`.

Additional resources: [SetIndices](Mesh.SetIndices.md), [GetIndexCount](Mesh.GetIndexCount.md).

---

## Declaration

```csharp
public uint GetIndexStart(int submesh,
int meshLod);
```

### Description

Gets the starting index location within the Mesh's index buffer, for the given `sub-mesh` and level of detail.
