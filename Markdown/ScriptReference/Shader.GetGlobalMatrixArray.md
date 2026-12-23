---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalMatrixArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalMatrixArray.html"
source_sha256: 6379f01f30a75c3476f24fedf637cf230602217f632f35855e8c4167a5351bf0
---

# [Shader](Shader.md).GetGlobalMatrixArray

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static Matrix4x4[] GetGlobalMatrixArray(string name);
```

## Declaration

```csharp
public static Matrix4x4[] GetGlobalMatrixArray(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets a global matrix array for all shaders previously set using [SetGlobalMatrixArray](Shader.SetGlobalMatrixArray.md).

---

## Declaration

```csharp
public static void GetGlobalMatrixArray(string name,
List<Matrix4x4> values);
```

## Declaration

```csharp
public static void GetGlobalMatrixArray(int nameID,
List<Matrix4x4> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| values | The list to hold the returned array. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Fetches a global matrix array into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
