---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.GetVectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.GetVectorArray.html"
source_sha256: 8d9f00a1de116c0ed57f6b9ffc61f36da1cff46173c5f5f185e0b4708f524a09
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).GetVectorArray

## Declaration

```csharp
public Vector4[] GetVectorArray(string name);
```

## Declaration

```csharp
public Vector4[] GetVectorArray(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a vector array from the property block.

Returns null if such property doesn't exist.

---

## Declaration

```csharp
public void GetVectorArray(string name,
List<Vector4> values);
```

## Declaration

```csharp
public void GetVectorArray(int nameID,
List<Vector4> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| values | The list to hold the returned array. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Fetch a vector array from the property block into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
