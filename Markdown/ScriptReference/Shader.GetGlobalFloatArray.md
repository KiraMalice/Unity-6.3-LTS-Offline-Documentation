---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.GetGlobalFloatArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.GetGlobalFloatArray.html"
source_sha256: b3412b3ef8a79a2da6cdcdfc07c536eacacec1121fe70895e7dcef3725541b63
---

# [Shader](Shader.md).GetGlobalFloatArray

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static float[] GetGlobalFloatArray(string name);
```

## Declaration

```csharp
public static float[] GetGlobalFloatArray(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Gets a global float array for all shaders previously set using [SetGlobalFloatArray](Shader.SetGlobalFloatArray.md).

---

## Declaration

```csharp
public static void GetGlobalFloatArray(string name,
List<float> values);
```

## Declaration

```csharp
public static void GetGlobalFloatArray(int nameID,
List<float> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| values | The list to hold the returned array. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Fetches a global float array into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
