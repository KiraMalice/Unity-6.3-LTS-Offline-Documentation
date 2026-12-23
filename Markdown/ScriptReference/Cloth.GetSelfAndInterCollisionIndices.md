---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth.GetSelfAndInterCollisionIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth.GetSelfAndInterCollisionIndices.html"
source_sha256: a2216cdd728518f6e4242bb51f47911f4d1dcadbc8f4959b431c824a342bfe6c
---

# [Cloth](Cloth.md).GetSelfAndInterCollisionIndices

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public void GetSelfAndInterCollisionIndices(List<uint> indices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indices | List to be populated with cloth particle indices that are used for self and/or inter collision. |

### Description

Get list of particles to be used for self and inter collision.

This allows you to access the cloth indices used for self and inter collision. The same set of indices is used in both situations if necessary. To enable self-collision, both self-collision distance and self-collision stiffness should be set to to non-zero values. To enable inter-collision, both inter-collision distance and inter-collision stiffness should be set to to non-zero values.
