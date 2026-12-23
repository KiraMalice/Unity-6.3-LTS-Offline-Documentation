---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetFloatArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetFloatArray.html"
source_sha256: d433ca3439c917860c5ba60cf2298ed410b571e03d4142abcd44e437f677618c
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetFloatArray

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
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| values | The array to set. |

### Description

Set a float array property.

Adds a float array property to the block. If a float array property with the given name already exists, the old value is replaced.  
  
The array length can't be changed once it has been added to the block. If you subsequently try to set a longer array into the same property, the length will be capped to the original length and the extra items you tried to assign will be ignored. If you set a shorter array than the original length, your values will be assigned but the original values will remain for the array elements beyond the length of your new shorter array.  
  
Additional resources: [SetVectorArray](MaterialPropertyBlock.SetVectorArray.md), [SetMatrixArray](MaterialPropertyBlock.SetMatrixArray.md).
