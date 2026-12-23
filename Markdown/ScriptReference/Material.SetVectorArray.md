---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetVectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetVectorArray.html"
source_sha256: 623200be59864d88a1ffc048deedefb6540d0b21de5969a02603f1520af344d8
---

# [Material](Material.md).SetVectorArray

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetVectorArray(string name,
Vector4[] values);
```

## Declaration

```csharp
public void SetVectorArray(int nameID,
Vector4[] values);
```

## Declaration

```csharp
public void SetVectorArray(string name,
List<Vector4> values);
```

## Declaration

```csharp
public void SetVectorArray(int nameID,
List<Vector4> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Property name. |
| values | Array of values to set. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |

### Description

Sets a vector array property.

Sets a vector array property on the material. If a vector array property with the given name already exists, the old value is replaced.  
  
The array length can't be changed once it has been added to the block. If you subsequently try to set a longer array into the same property, the length will be capped to the original length and the extra items you tried to assign will be ignored. If you set a shorter array than the original length, your values will be assigned but the original values will remain for the array elements beyond the length of your new shorter array.  
  
Array parameters are not exposed in the material inspector, nor serialized with the material asset. But they can be set and queried with `SetFloatArray`, `SetColorArray`, `SetVectorArray`, `SetMatrixArray` and the corresponding getters from scripts at runtime.  
  
Additional resources: [GetVectorArray](Material.GetVectorArray.md), [SetColorArray](Material.SetColorArray.md).
