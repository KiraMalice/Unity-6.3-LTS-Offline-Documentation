---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshWriteData.SetAllIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshWriteData.SetAllIndices.html"
source_sha256: 9e3539d69ab30a3d05382bafe12140f5308f2353a2b7e3735ff2a213b7c48280
---

# [MeshWriteData](UIElements.MeshWriteData.md).SetAllIndices

## Declaration

```csharp
public void SetAllIndices(ushort[] indices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indices | The array of indices to copy from. The length of the array must match the allocated index count. |

### Description

Fills the values of the allocated indices with values copied directly from an array. Each 3 consecutive indices form a single triangle.

When this method is called, it is not possible to use SetNextIndex to fill the indices.

---

## Declaration

```csharp
public void SetAllIndices(NativeSlice<ushort> indices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indices | The array of indices to copy from. The length of the array must match the allocated index count. |

### Description

Fills the values of the allocated indices with values copied directly from an array. Each 3 consecutive indices form a single triangle.

When this method is called, it is not possible to use SetNextIndex to fill the indices.
