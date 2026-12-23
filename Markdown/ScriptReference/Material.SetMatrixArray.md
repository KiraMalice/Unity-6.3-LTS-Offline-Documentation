---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetMatrixArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetMatrixArray.html"
source_sha256: 6c230ff6f44ee5218364b226df4f0ec3cb215b2c60767892744e6d2f57ad08ac
---

# [Material](Material.md).SetMatrixArray

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetMatrixArray(string name,
Matrix4x4[] values);
```

## Declaration

```csharp
public void SetMatrixArray(int nameID,
Matrix4x4[] values);
```

## Declaration

```csharp
public void SetMatrixArray(string name,
List<Matrix4x4> values);
```

## Declaration

```csharp
public void SetMatrixArray(int nameID,
List<Matrix4x4> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Property name. |
| values | Array of values to set. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |

### Description

Sets a matrix array property.

Sets a matrix array property on the material. If a matrix array property with the given name already exists, the old value is replaced.  
  
The array length can't be changed once it has been added to the block. If you subsequently try to set a longer array into the same property, the length will be capped to the original length and the extra items you tried to assign will be ignored. If you set a shorter array than the original length, your values will be assigned but the original values will remain for the array elements beyond the length of your new shorter array.  
  
Array parameters are not exposed in the material inspector, nor serialized with the material asset. But they can be set and queried with `SetFloatArray`, `SetColorArray`, `SetVectorArray`, `SetMatrixArray` and the corresponding getters from scripts at runtime.  
  
Additional resources: [GetMatrixArray](Material.GetMatrixArray.md).
