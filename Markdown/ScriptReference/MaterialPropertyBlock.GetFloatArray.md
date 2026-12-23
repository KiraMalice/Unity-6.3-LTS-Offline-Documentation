---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetFloatArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetFloatArray.html"
source_sha256: 521944f7a6eb131135c96b2485ecde3f3bd16259112188fafb25fc7053ccae4f
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetFloatArray

## Declaration

```csharp
public float[] GetFloatArray(string name);
```

## Declaration

```csharp
public float[] GetFloatArray(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a float array from the property block.

Returns null if such property doesn't exist.

---

## Declaration

```csharp
public void GetFloatArray(string name,
List<float> values);
```

## Declaration

```csharp
public void GetFloatArray(int nameID,
List<float> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| values | The list to hold the returned array. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Fetch a float array from the property block into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
