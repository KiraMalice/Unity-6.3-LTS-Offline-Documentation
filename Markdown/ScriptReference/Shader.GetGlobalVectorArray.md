---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalVectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalVectorArray.html"
source_sha256: c3fa4b3d741491de0f97987acf3d747f1c7872b083124e50dfa01da185f376c5
---

# [Shader](Shader.md).GetGlobalVectorArray

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static Vector4[] GetGlobalVectorArray(string name);
```

## Declaration

```csharp
public static Vector4[] GetGlobalVectorArray(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets a global vector array for all shaders previously set using [SetGlobalVectorArray](Shader.SetGlobalVectorArray.md).

---

## Declaration

```csharp
public static void GetGlobalVectorArray(string name,
List<Vector4> values);
```

## Declaration

```csharp
public static void GetGlobalVectorArray(int nameID,
List<Vector4> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| values | The list to hold the returned array. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Fetches a global vector array into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
