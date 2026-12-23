---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetMatrixArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetMatrixArray.html"
source_sha256: 9184303972f2b6c5fcadb4fc93c0d95f62568ddaf281e23e9e7bd3d4e33858c8
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetMatrixArray

## Declaration

```csharp
public Matrix4x4[] GetMatrixArray(string name);
```

## Declaration

```csharp
public Matrix4x4[] GetMatrixArray(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a matrix array from the property block.

Returns null if such property doesn't exist.

---

## Declaration

```csharp
public void GetMatrixArray(string name,
List<Matrix4x4> values);
```

## Declaration

```csharp
public void GetMatrixArray(int nameID,
List<Matrix4x4> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| values | The list to hold the returned array. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Fetch a matrix array from the property block into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
