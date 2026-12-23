---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetMatrixArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetMatrixArray.html"
source_sha256: 1371474af911bc44f82485509f1691fe0cb8027fa6df3877f2c8230c4c2e3c1a
---

# [Material](Material.md).GetMatrixArray

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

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
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |

### Description

Get a named matrix array.

Additional resources: [SetMatrixArray](Material.SetMatrixArray.md).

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
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| values | The list to hold the returned array. |

### Description

Fetch a named matrix array into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
