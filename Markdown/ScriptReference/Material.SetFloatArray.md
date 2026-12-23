---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetFloatArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetFloatArray.html"
source_sha256: 0b2abb18e53a18f1892fe8c07b54c07449c323d1cd91b0e7fd9b385a9b3b3b4b
---

# [Material](Material.md).SetFloatArray

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetFloatArray(string name,
float[] values);
```

## Declaration

```csharp
public void SetFloatArray(int nameID,
float[] values);
```

## Declaration

```csharp
public void SetFloatArray(string name,
List<float> values);
```

## Declaration

```csharp
public void SetFloatArray(int nameID,
List<float> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Property name. |
| nameID | Property name ID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| values | Array of values to set. |

### Description

Sets a float array property.

Sets a float array property on the material. If a float array property with the given name already exists, the old value is replaced.  
  
The array length can't be changed once it has been added to the block. If you subsequently try to set a longer array into the same property, the length will be capped to the original length and the extra items you tried to assign will be ignored. If you set a shorter array than the original length, your values will be assigned but the original values will remain for the array elements beyond the length of your new shorter array.  
  
Array parameters are not exposed in the material inspector, nor serialized with the material asset. But they can be set and queried with `SetFloatArray`, `SetColorArray`, `SetVectorArray`, `SetMatrixArray` and the corresponding getters from scripts at runtime.  
  
Additional resources: [GetFloatArray](Material.GetFloatArray.md).
