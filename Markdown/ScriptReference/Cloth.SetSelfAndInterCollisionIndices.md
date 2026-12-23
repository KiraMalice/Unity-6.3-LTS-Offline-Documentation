---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth.SetSelfAndInterCollisionIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth.SetSelfAndInterCollisionIndices.html"
source_sha256: 7e66012b905ed4b5fb04456b7edf23d883a6f378b3ad088cfae6ab9e1fa949aa
---

# [Cloth](Cloth.md).SetSelfAndInterCollisionIndices

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public void SetSelfAndInterCollisionIndices(List<uint> indices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indices | List of cloth particles indices to use for cloth self and/or inter collision. |

### Description

This allows you to set the cloth indices used for self and inter collision.

The same set of indices is used in both situations if necessary. To enable self-collision, both self-collision distance and self-collision stiffness should be set to to non-zero values. To enable inter-collision, both inter-collision distance and inter-collision stiffness should be set to to non-zero values.
