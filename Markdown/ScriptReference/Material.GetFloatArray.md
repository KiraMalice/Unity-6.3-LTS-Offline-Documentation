---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetFloatArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetFloatArray.html"
source_sha256: 577d9a03a3225eabbbef54125eb3201b118170ea80ec1c4f0d555dd1ec530117
---

# [Material](Material.md).GetFloatArray

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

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
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |

### Description

Get a named float array.

Additional resources: [SetFloatArray](Material.SetFloatArray.md).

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
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |
| values | The list to hold the returned array. |

### Description

Fetch a named float array into a list.

The list will be resized to the array size, or cleared if such property doesn't exist. Memory allocation is guaranteed not to happen during the function call.
