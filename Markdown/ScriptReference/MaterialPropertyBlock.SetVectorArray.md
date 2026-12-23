---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetVectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetVectorArray.html"
source_sha256: dc36f60c34423b5d155c5e602cfed295efc07b853ef8d024da3a98d2f039bae9
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetVectorArray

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
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| values | The array to set. |
| name | The name of the property. |

### Description

Set a vector array property.

Adds a vector array property to the block. If a vector array property with the given name already exists, the old value is replaced.  
  
The array length can't be changed once it has been added to the block. If you subsequently try to set a longer array into the same property, the length will be capped to the original length and the extra items you tried to assign will be ignored. If you set a shorter array than the original length, your values will be assigned but the original values will remain for the array elements beyond the length of your new shorter array.  
  
Additional resources: [SetFloatArray](MaterialPropertyBlock.SetFloatArray.md), [SetMatrixArray](MaterialPropertyBlock.SetMatrixArray.md).
