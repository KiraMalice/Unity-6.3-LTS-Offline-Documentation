---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetColorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetColorArray.html"
source_sha256: 49cb800c511265e231a93b575f6d0f652f48d31206c29247b33269ccc7e41b8c
---

# [Material](Material.md).SetColorArray

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetColorArray(string name,
Color[] values);
```

## Declaration

```csharp
public void SetColorArray(int nameID,
Color[] values);
```

## Declaration

```csharp
public void SetColorArray(string name,
List<Color> values);
```

## Declaration

```csharp
public void SetColorArray(int nameID,
List<Color> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Property name. |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| values | Array of values to set. |

### Description

Sets a color array property.

Sets a color array property on the material. If a color array property with the given name already exists, the old value is replaced.  
  
It is just an alias to [SetVectorArray](Material.SetVectorArray.md), only colors are cast to vectors. No sRGB-linear conversion is done during the function call.  
  
The array length can't be changed once it has been added to the block. If you subsequently try to set a longer array into the same property, the length will be capped to the original length and the extra items you tried to assign will be ignored. If you set a shorter array than the original length, your values will be assigned but the original values will remain for the array elements beyond the length of your new shorter array.  
  
Array parameters are not exposed in the material inspector, nor serialized with the material asset. But they can be set and queried with `SetFloatArray`, `SetColorArray`, `SetVectorArray`, `SetMatrixArray` and the corresponding getters from scripts at runtime.  
  
Additional resources: [GetColorArray](Material.GetColorArray.md), [SetVectorArray](Material.SetVectorArray.md).
