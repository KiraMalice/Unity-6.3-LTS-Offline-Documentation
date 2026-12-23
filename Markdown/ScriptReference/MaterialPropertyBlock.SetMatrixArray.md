---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetMatrixArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetMatrixArray.html"
source_sha256: e89268f1b14b84600ff1ca5c4ba9340c16d88e8725bf88407dd23f0d523ebb67
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetMatrixArray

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
| name | The name of the property. |
| values | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| nameID | The array to set. |

### Description

Set a matrix array property.

Adds a matrix array property to the block. If a matrix array property with the given name already exists, the old value is replaced.  
  
The array length can't be changed once it has been added to the block. If you subsequently try to set a longer array into the same property, the length will be capped to the original length and the extra items you tried to assign will be ignored. If you set a shorter array than the original length, your values will be assigned but the original values will remain for the array elements beyond the length of your new shorter array.  
  
Additional resources: [SetFloatArray](MaterialPropertyBlock.SetFloatArray.md), [SetVectorArray](MaterialPropertyBlock.SetVectorArray.md).
